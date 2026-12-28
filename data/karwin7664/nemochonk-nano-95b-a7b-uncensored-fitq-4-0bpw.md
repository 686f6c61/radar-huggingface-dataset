# karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw es un checkpoint cuantizado en formato FITQ 1.0 (Fewest-Instruction Trellis Quantization, extensión `.fitq`) de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, a su vez derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo base es un Mixture-of-Experts de 95B parámetros totales con 7B activos ("A7B") de la familia Mistral 5 con encoder de visión tipo Pixtral, y el autor es karwin7664, que lo convierte y publica con la herramienta `fitq v1.0.2`.

La conversión usa una receta exacta: bitrate promedio de tronco de 4.0 bpw (`--quality fast`) y encoder de visión cuantizado a int8 (`--vision int8`). El payload `model.fitq` ocupa 50.448.747.782 bytes (50,45 GB / 46,98 GiB), con 44.513 tensores y SHA-256 `d67dd9bc56af9b9de65d9d018ebfcebfa5b535aaf0b748539d7ffa28d3ab5c0a`, verificado mediante `python -m fitq.verify` (PASS) y `vx inspect`.

Su relevancia es doble: reduce un modelo MoE de 95B a un único fichero portable ejecutable en un abanico amplio de GPUs NVIDIA (desde Volta `sm_70` hasta Blackwell `sm_120`) y Apple Metal a través de los motores CUDAXceed, y lo hace con una variante "Uncensored" del modelo base, orientada a usuarios que necesitan respuestas sin filtros de rechazo. La ficha se dirige a evaluar ese compromiso entre tamaño, portabilidad y disponibilidad de tooling (solo CUDAXceed y `fitq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con encoder de vision tipo Pixtral (el modelo base pertenece a la familia referenciada como "mistral5") |
| Parametros totales | 95B (segun nombre del modelo; no se detalla desglose en la model card) |
| Parametros activos | 7B (segun nombre del modelo, variante A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization) a 4.0 bpw promedio en el tronco; encoder de vision en int8 |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (declarada como `other` en la metadata) |
| Formato de pesos | `.fitq` (FITQ v1, unico fichero `model.fitq`, 50,45 GB) |

Otros datos verificados: repositorio de 50,5 GB, 44.513 tensores, 4 claves en la cabecera FITQ, datos en el offset 16.535.680 y 50.431.737.278 bytes de tensores. No se indica en la model card si se ofrece otra cuantizacion (por ejemplo GGUF o safetensors).

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros totales con 7B activos por token, adscrito a la familia "mistral5" y con capacidad de visión mediante un encoder tipo Pixtral, tal como indican las etiquetas (`moe`, `pixtral`, `vision`, `image-text-to-text`). Esto implica que solo una fracción reducida de los pesos se procesa por token, lo que explica que un checkpoint de 95B pueda comprimirse a ~47 GiB a 4 bpw sin degradar la latencia de forma proporcional al tamaño total.

El checkpoint publicado por karwin7664 es una cuantización, no un reentrenamiento. La model card detalla el proceso: `fitq quantize --model OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored --bpw 4.0 --quality fast --vision int8`, con verificación posterior mediante `python -m fitq.verify --write-sha256` y `SHA256SUMS.txt`. El formato FITQ 1.0 se describe como determinista y neutral respecto al hardware: el mismo `model.fitq` se ejecuta en CUDA (`sm_70`, `sm_80`, `sm_86`, `sm_89`, `sm_90`, `sm_100`, `sm_120`) y en Metal sin reconversión específica por arquitectura. No hay información sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO; tampoco sobre la naturaleza exacta del ajuste "Uncensored" aplicado por OpenUncensored.

## Capacidades

- Generación de texto e imágenes a texto desde el pipeline declarado (`image-text-to-text`), con encoder de visión cuantizado a int8.
- Razonamiento y decodificación MoE con 7B parámetros activos por token sobre un total de 95B.
- Capacidad multilingüe limitada a inglés, coreano, chino y japonés (etiquetas `en`, `ko`, `zh`, `ja`); no se declara soporte de español ni de otras lenguas.
- No se documenta en la model card soporte explícito de tool calling, function calling, agentes ni modo de razonamiento extendido.
- La variante "Uncensored" apunta a respuestas sin rechazos sistemáticos por filtros de seguridad del modelo base, como posición declarada por el autor (sin evaluación publicada).
- Formato portátil: el fichero `.fitq` está pensado para ejecutarse con los motores CUDAXceed y sus forks por arquitectura.

## Casos de uso

- Despliegue en GPUs antiguas o de gama media: el formato FITQ 1.0 permite ejecutar el mismo `model.fitq` en Volta (V100/Titan V), Turing (T4, 2080 Ti), Ampere (A100, RTX 30), Ada (L40S, RTX 40), Hopper (H100/H200) y Blackwell mediante los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed, sin reconvertir el checkpoint en cada máquina.
- Evaluación de modelos cuantizados en investigación: el repositorio incluye `python -m fitq.verify` y `vx inspect` con SHA-256 público del payload (`d67dd9bc...`), lo que permite reproducir un baseline de calidad a 4.0 bpw frente al modelo base sin cuantizar y medir el impacto en razonamiento y visión.
- Procesamiento multimodal de documentos en inglés, coreano, chino o japonés: el encoder Pixtral permite describir imágenes o extraer texto de capturas y figuras; la cuantización int8 del encoder reduce la huella sin eliminar la ruta de visión.
- Registro y clasificación de contenido sensible: la etiqueta "Uncensored" lo orienta a tareas donde los filtros del modelo base resultan limitantes (análisis de contenido adulto, seguridad, moderación forense, redacción sin eufemismos), aunque el responsable del despliegue debe aplicar sus propios controles de uso.
- Prototipado de agentes y asistentes en condensadores MoE: con 7B activos, los costes por token son mucho menores que en modelos densos de tamaño comparable, aunque la model card no confirme tool calling nativo; conviene validarlo antes de integrarlo en pipelines.
- Ahorro de almacenamiento y ancho de banda en flotas heterogéneas: un único fichero de 50,45 GB saneado por checksum simplifica la distribución del mismo artefacto a nodos con GPUs NVIDIA de distintas generaciones y a equipos Apple con Metal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, MMMU ni mediciones de latencia o throughput; tampoco hay comparación cuantificada de degradación respecto al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload pesa 46,98 GiB; con overhead de activaciones y KV cache a 4.0 bpw, caben esperar alrededor de 48-55 GiB en GPU para el tronco más el encoder de visión int8, aunque no se publican cifras de memoria máxima.
- GPU recomendadas: H100 SXM5/PCIe/NVL, H200 y GH200 (HopperXceed, `sm_90a`, tier primario); A100 y CMP 170HX (AmpereXceed, `sm_80/86`, tier primario); B200/B300/RTX PRO 6000/RTX 50/DGX Spark (BlackwellXceed, `sm_120a/121a` nativo y `sm_100a/103a` portable); L40S y RTX 6000 Ada (AdaXceed, `sm_89`, tier compatible); V100 y Titan V (VoltaXceed, `sm_70`, primario).
- Cabe en GPU de consumo: en RTX 40 y RTX 50 (AdaXceed / BlackwellXceed) a nivel de soporte nativo, aunque 47 GiB superan la VRAM de cualquier tarjeta consumer individual (24-32 GiB); haría falta repartir el modelo en varias GPUs o usar offload a RAM, opción que no se documenta.
- Opciones de despliegue: motores CUDAXceed y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed) y Metal en Apple; el conversor y verificador es `fitq-Volta`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `.fitq` no es GGUF ni safetensors estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw (este) | 95B totales / 7B activos (MoE) | no disponible | mistral-5-ecosystem-open-weight-license | `.fitq` 4.0 bpw, 50,45 GB, solo CUDAXceed/Metal |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base directo) | 95B / 7B activos | no disponible | no disponible en la informacion proporcionada | pesos sin cuantizar, presumiblemente safetensors |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base original) | 95B / 7B activos | no disponible | no disponible en la informacion proporcionada | pesos originales |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa de rendimiento entre las tres variantes no está disponible: el autor solo publica los checksums y las comprobaciones de integridad, no evaluaciones de calidad tras cuantizar.

## Limitaciones y advertencias

- Solo existe ruta de ejecución documentada con CUDAXceed y sus forks; no hay soporte declarado en vLLM, llama.cpp, Ollama, TGI ni transformers estándar, lo que limita la integración en stacks convencionales.
- La cuantización a 4.0 bpw con `--quality fast` introduce un compromiso de calidad no cuantificado; no hay benchmarks que confirmen la fidelidad respecto al modelo sin cuantizar.
- La variante "Uncensored" puede aumentar la probabilidad de contenidos inapropiados, tóxicos o inexactos y traslada al operador la responsabilidad de moderación y filtrado en producción.
- Sesgos conocidos y riesgo de alucinación: no documentados explícitamente por el autor; al proceder de una versión "Uncensored" y de un preview, el riesgo de respuestas afirmativas sin base factual no está acotado.
- Multilingüismo limitado: la model card solo declara en, ko, zh y ja; no hay evidencia de uso en español ni de otros idiomas, ni de contexto máximo soportado.
- Licencia: `mistral-5-ecosystem-open-weight-license` (registrada como `other`). Las condiciones de uso comercial, redistribución y atribución deben revisarse en `LICENSE.md` (3.010 bytes) antes de un despliegue productivo; no se detalla si la cuantización y re-publicación por parte de un tercero están amparadas por la licencia.
- El autor de la cuantización (karwin7664) sigue publicando cambios (la actividad se registró el mismo día de la consulta); conviene fijar la revisión y verificar el SHA-256 del payload antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Uncensored-FITQ-4.0bpw
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Forks por arquitectura: https://github.com/wjsghk7664/AmpereXceed, https://github.com/wjsghk7664/VoltaXceed, https://github.com/wjsghk7664/TuringXceed, https://github.com/wjsghk7664/HopperXceed, https://github.com/wjsghk7664/AdaXceed, https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantizacion fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks del ecosistema: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del proyecto: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
