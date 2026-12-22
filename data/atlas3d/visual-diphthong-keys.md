# Atlas3D/visual-diphthong-keys

## Resumen

Atlas3D Visual Diphthong Keys es un conjunto de siete adaptadores residuales en dominio wavelet, de entre 25,66 y 27,55 KB cada uno (188 KB en total), publicados por Atlas3D para siete VAE de producción congelados: Flux2, MiniMax H3 Image, Qwen-Image 2.1, Wan Alpha v2 RGB, SD 1.5 ft-mse, SDXL fp32 y Ostris Tokenizer DI16 v1. No es un modelo generativo, sino un artefacto de post-procesado espectral que se aplica estrictamente después del decodificador del VAE, sin reentrenar ni el VAE ni el DiT asociado.

El problema que aborda es el cierre sin pérdidas de la reconstrucción: según el autor, cerrar el error de reconstrucción de un VAE de producción hasta píxeles bit-exactos cuesta entre 3,81 y 6,00 bpd, más bits que comprimir la imagen original con LOCO-I (3,726 bpd). La causa identificada son las transiciones de adyacencia en espacio de píxel que los VAE borran en las subbandas de alta frecuencia (LH, HL, HH) de YCoCg-R con CDF 5/3. Cada clave actúa sobre esas subbandas, deja intacta la banda LL y garantiza un apagado exacto bit a bit (Toggle-OFF = 0,0) cuando strength = 0,0.

La relevancia práctica es acotada pero concreta: se trata de un mecanismo de corrección de artefactos de alta frecuencia y de mejora de la fidelidad espectral con un coste de almacenamiento despreciable y una latencia de unos 14 ms por imagen de 512×512 en una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador residual en dominio wavelet (YCoCg-R + CDF 5/3, subbandas LH, HL, HH) aplicado tras el decodificador VAE congelado |
| Parametros totales | No disponible (el autor solo publica el tamano en disco de cada clave) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Cuantizacion 6-gon (lattice hexagonal) de 3,0 bpw con compresion xz |
| Idiomas soportados | No aplica (procesa imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | Ficheros .key.xz (claves espectrales comprimidas con xz), con SHA256SUMS.txt para verificacion |

## Arquitectura y entrenamiento

El componente es un adaptador residual que opera en el espacio wavelet de la imagen ya decodificada por el VAE. La transformacion usa YCoCg-R (Malvar y Sullivan, 2003) y el filtro de lifting CDF 5/3 (Le Gall-Tabatabai, 1988; Sweldens, 1996), y el adaptador se cuantiza sobre una retícula hexagonal 6-gon (Conway y Sloane, 1988) a 3,0 bpw, con compresion posterior en xz que deja cada clave en torno a 26-28 KB. La banda LL no se modifica, lo que evita deriva de baja frecuencia.

El entrenamiento emplea cuantizacion consciente (QAT) con perdidas espectrales continuas: fidelidad Charbonnier, alineacion de bordes mediante Sobel, energia laplaciana de parche local y coincidencia de covarianza Diphthong-Gram entre canales (Y, Co, Cg). Los datos de entrenamiento son exclusivamente los recortes sin perdidas 512×512 de Kodak24 kodim01..18, y la evaluacion se realiza sobre kodim19..24, no vistos. El autor declara explicitamente `certifies_zero_unknowns: false`, es decir, no certifica ausencia de casos desconocidos fuera de ese dominio. La version v1 fue descartada antes de su publicacion porque la inspeccion visual manual detecto artefactos de tablero de ajedrez en la mejilla del loro de kodim23; v2 se reconstruyo con perdidas QAT 6-gon continuas sin tablero.

## Capacidades

- Restauracion de energia de alta frecuencia (Laplacian HF) y nitidez de bordes (Sobel) en imagenes decodificadas por VAE congelados.
- Reduccion de artefactos de ringing, documentada en MiniMax H3 Image VAE.
- Reduccion de la divergencia Jensen-Shannon (JSD) entre distribuciones de transiciones de pixel ("diphthongs") en varios de los VAE evaluados.
- Apagado exacto bit a bit: con strength = 0,0 la salida es identica a la entrada (Toggle-OFF = 0,0 en las siete claves).
- Aplicacion sin reentrenamiento del VAE ni del DiT: funciona como post-proceso sobre la salida del decodificador.
- Verificacion offline de integridad mediante `verify_keys.py --strict-sums` y SHA256SUMS.txt.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni multilingues.

## Casos de uso

- Post-proceso de pipelines de difusion en produccion: aplicar la clave correspondiente tras la decodificacion del VAE (Flux2, SDXL, SD 1.5, Qwen-Image, Wan, MiniMax H3) para recuperar definicion en bordes y texturas de alta frecuencia con un coste de 14-16 ms por imagen de 512×512 y 27 KB de disco.
- Archivado con cierre sin perdidas: en flujos donde se necesita reconstruccion bit-exacta de la imagen original a partir de la salida del VAE, la clave reduce el coste de cierre entre 0,0001 y 0,0599 bpd segun el VAE, acercandolo a los esquemas de compresion sin perdidas clasicos.
- Control de calidad visual en generacion de video e imagen con Wan Alpha v2 y MiniMax H3: la clave eleva la energia laplaciana y la metrica Sobel, lo que resulta util cuando el VAE produce salidas excesivamente suavizadas.
- Evaluacion comparativa de VAE: las siete claves permiten medir de forma aislada cuanto de la perdida de alta frecuencia es atribuible al decodificador y cuanto es recuperable mediante un adaptador de 27 KB.
- Integracion en herramientas de restauracion de imagenes generadas: el script `apply_visual_diphthong_key.py` acepta una imagen de entrada y un parametro strength, por lo que puede envolverse en un pipeline de procesado por lotes.
- Verificacion de reproducibilidad en investigacion: el repositorio incluye JSON con las metricas en bruto de las siete claves en RTX 4090, util para replicar resultados sobre kodim19..24.
- Uso como referencia metodologica: el enfoque de adaptador wavelet cuantizado a 3,0 bpw con retícula hexagonal es reutilizable para otros VAE no incluidos en el conjunto.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre kodim19..24 (512×512, no vistos), en RTX 4090, version v2:

| VAE congelado | Clave (xz) | Infer. (ms/512) | ΔPSNR (dB) | ΔHF Lap PSNR (dB) | HF Lap Energy (base → clave) | Sobel Edge (base → clave) | Diphthong JSD (base → clave) | ΔLossless bpd | Toggle-OFF |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Flux2 VAE (336 MB) | 27,31 KB | 14,59 | +0,204 | +0,531 | 0,9896 → 0,9609 | 0,9859 → 0,9957 | 0,00842 → 0,02070 | -0,0599 | 0,0 |
| MiniMax H3 Image VAE (1,17 GB) | 25,66 KB | 15,67 | +0,482 | +0,774 | 0,9891 → 0,8326 | 0,9995 → 0,9033 | 0,02849 → 0,02282 | -0,0597 | 0,0 |
| Qwen-Image 2.1 VAE (676 MB) | 27,55 KB | 14,33 | -0,305 | -0,170 | 0,8522 → 0,9400 | 0,9285 → 0,9807 | 0,03657 → 0,02552 | -0,0177 | 0,0 |
| Wan Alpha v2 RGB VAE | 26,25 KB | 14,11 | -0,063 | -0,348 | 0,8849 → 0,9532 | 0,7472 → 0,8437 | 0,07115 → 0,04789 | -0,0001 | 0,0 |
| SD 1.5 ft-mse VAE | 26,83 KB | 14,05 | +0,064 | +0,143 | 0,8770 → 0,8598 | 0,8748 → 0,8668 | 0,01176 → 0,02642 | -0,0285 | 0,0 |
| SDXL VAE (fp32) | 27,28 KB | 14,84 | -0,024 | -0,140 | 0,8362 → 0,8617 | 0,8578 → 0,8616 | 0,01273 → 0,04879 | +0,0030 | 0,0 |
| Ostris Tokenizer DI16 v1 | 27,20 KB | 14,68 | -0,029 | -0,060 | 0,8391 → 0,8550 | 0,8859 → 0,8992 | 0,01094 → 0,02890 | -0,0028 | 0,0 |

El autor reconoce un compromiso explicito: en Qwen-Image 2.1, Wan Alpha v2, SDXL fp32 y Ostris DI16, la recuperacion de energia laplaciana y de nitidez Sobel supone una perdida de PSNR de pixel de entre 0,024 y 0,305 dB. En MiniMax H3 el efecto es el contrario, con +0,482 dB de PSNR y +0,774 dB de HF Lap PSNR. No se han publicado resultados de benchmarks sobre dominios distintos de Kodak24.

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el autor solo reporta tiempos de inferencia en RTX 4090 (14,05-15,67 ms por imagen de 512×512). Dado que la clave ocupa 27 KB y actua como post-proceso sobre la imagen decodificada, el consumo adicional de memoria deberia ser minimo frente al del VAE y el DiT que ya esten cargados.
- GPU recomendadas: RTX 4090 es la unica GPU con mediciones publicadas. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: si, cabe en cualquier GPU consumer, ya que el cuello de botella es el VAE y el DiT del pipeline, no la clave.
- Despliegue: script propio `apply_visual_diphthong_key.py` (linea de comandos con --key, --input, --output y --strength) y `verify_keys.py --strict-sums` para verificacion offline. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: 14,05-15,67 ms por imagen de 512×512 en RTX 4090 segun el VAE; no se publica throughput para lotes ni para resoluciones mayores.

## Comparativa con modelos similares

No se identifican alternativas publicadas equivalentes en la informacion disponible. Los elementos comparables serian los propios VAE congelados a los que se aplican las claves, cuyos tamanos se citan en la tabla de benchmarks (Flux2 VAE 336 MB, MiniMax H3 Image VAE 1,17 GB, Qwen-Image 2.1 VAE 676 MB), frente a los cuales la clave ocupa entre 25,66 y 27,55 KB y no requiere reentrenamiento. No hay datos sobre otros adaptadores residuales wavelet, esquemas de cuantizacion 6-gon comparables ni metricas de terceros.

## Limitaciones y advertencias

- Dominio de evaluacion muy restringido: entrenamiento solo con kodim01..18 y evaluacion solo con kodim19..24, todos recortes de 512×512 de Kodak24. El propio autor declara `certifies_zero_unknowns: false`.
- Compromiso de metricas no uniforme: en cuatro de los siete VAE se pierde PSNR de pixel (hasta -0,305 dB en Qwen-Image 2.1) a cambio de ganar energia de alta frecuencia y nitidez de bordes.
- El efecto sobre Diphthong JSD empeora en Flux2, SD 1.5, SDXL y Ostris DI16 respecto a la salida base del VAE.
- No hay garantia de generalizacion a resoluciones distintas de 512×512, a imagenes fuera de Kodak24 ni a otros VAE no listados.
- Requisito operativo para SDXL: el VAE `stabilityai/sdxl-vae` debe decodificarse siempre en fp32; en fp16 produce NaN o imagenes negras.
- La version v1 presento artefactos visuales de tablero de ajedrez detectados en revision humana; conviene mantener revision visual manual en cualquier despliegue, ya que las metricas automaticas no los detectaron.
- Licencia MIT: permisiva para uso comercial, sin restricciones de atribucion mas alla de conservar el aviso de copyright.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con un tamano de repo de 0,0 GB; la madurez y el soporte de la comunidad son inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/visual-diphthong-keys
- Repositorio de codigo y teoria: https://github.com/Atlas3DSS/visual-diphthongs
- Dataset companion: https://huggingface.co/datasets/Atlas3D/visual-diphthongs
- Referencias citadas por el autor: Malvar y Sullivan (2003, YCoCg-R); Sweldens (1996) y Le Gall-Tabatabai (1988, CDF 5/3); Conway y Sloane (1988, cuantizacion hexagonal 6-gon); Weinberger et al. (1996, LOCO-I). No se proporcionan URL directas para estas referencias.
