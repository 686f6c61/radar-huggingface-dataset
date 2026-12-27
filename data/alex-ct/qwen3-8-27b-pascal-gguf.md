# Alex-CT/Qwen3.8-27B-Pascal-GGUF

## Resumen

Qwen3.8-27B-Pascal-GGUF es una cuantizacion en formato GGUF de `Qwen/Qwen3.8-27B`, publicada por el usuario Alex-CT el 8 de diciembre de 2026. El modelo base lo desarrolla el equipo Qwen, es un transformer denso de 27.656.242.176 parametros (27,7B) con entrada de imagen y texto, y esta cuantizado especificamente para ejecutarse en las unidades de enteros de 8 bits (DP4A) de las GPU NVIDIA Pascal: Quadro P-series, GTX 10-series y Tesla P-series.

El problema que resuelve es la imposibilidad practica de ejecutar modelos de ~27B en GPUs Pascal con 16 GB o 24 GB de VRAM usando los formatos y kernels habituales de llama.cpp. La cuantizacion combina IQ4_XS (GPTQ) para el 93 % de los pesos, incluida la cabeza de salida, con Q8_0 para los embeddings de palabras y las proyecciones de clave y valor, y anade una cabeza de borrador (draft head) dentro del propio archivo para decodificacion especulativa con especificacion MTP. Requiere el fork `llama.cpp-pascal`, no el llama.cpp original. Es relevante porque permite inferencia multimodal local de un modelo de gama 27B en hardware de 2016-2018, con velocidades reportadas de 47,5 a 64,2 tokens/s de escritura en configuraciones de dos tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (el modelo base Qwen3.8-27B) |
| Parametros totales | 27.656.242.176 (27,7B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (en los benchmarks del autor se usa contexto 8192) |
| Tipos de cuantizacion | GGUF IQ4_XS (GPTQ, 93 % de pesos, incluida la cabeza de salida) + Q8_0 (embeddings y proyecciones K/V); cache K/V en IQ4_NL en los benchmarks |
| Idiomas soportados | No disponible (no declarados en la informacion proporcionada) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo + mmproj Q8_0 para imagenes) |

Otros datos: tamano del repositorio 32,6 GB; archivo principal `Qwen3.8-27B-Pascal-IQ4_XS.gguf` de 15,5 GB; proyector `mmproj-Qwen3.8-27B-Pascal-Q8_0.gguf` de 0,5 GB. Descargas: 865; likes: 0.

## Arquitectura y entrenamiento

La arquitectura es la del modelo base, un transformer denso de 27,7B parametros con capacidad multimodal de entrada imagen-texto (etiqueta `image-text-to-text`). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre el uso de RLHF o DPO en el modelo base.

La innovacion tecnica del archivo es la cuantizacion especifica para Pascal: IQ4_XS generado con GPTQ para el 93 % de los pesos (incluida la cabeza de salida), Q8_0 para los embeddings de palabras y las proyecciones de clave y valor, todo con DP4A para las GPU Pascal. La matriz de importancia (imatrix) para la cuantizacion proviene de Unsloth. La cabeza de borrador (draft head) esta incluida en el mismo archivo GGUF, lo que habilita la decodificacion especulativa mediante `--spec-type draft-mtp`. El proyector Q8_0 (`mmproj`) aporta la vision por imagenes. El modelo base incluye, segun la model card, etiquetas think (modo de razonamiento).

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Capacidad multimodal de entrada: comprende imagenes junto con texto mediante el proyector mmproj Q8_0.
- Razonamiento con etiquetas think (heredado del modelo base Qwen3.8-27B).
- Decodificacion especulativa con cabeza de borrador integrada (`draft-mtp`).
- Compatible con endpoints tipo servidor (`endpoints_compatible`) expuesto por `llama-server`.
- Capacidades exactas de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de 27B en estaciones de trabajo con 2 x Quadro P5000 (16 GB) o P6000 (24 GB): el archivo IQ4_XS cabe en dos tarjetas de 16 GB y ofrece 47,5-64,2 tokens/s de escritura segun el autor, lo que hace viable un asistente conversacional local sin GPU moderna.
- Analisis de imagenes en entornos aislados: con `mmproj` y `--mmproj` se puede procesar documentacion escaneada, capturas o fotografias usando `image-text-to-text` sin salida a red, con el servidor en `http://localhost:8080`.
- Investigacion sobre cuantizacion para hardware antiguo: los datos de KLD contra BF16 (0,0832 en chats reales, 0,0124 en codigo) permiten evaluar con rigor el coste de cuantizar para Pascal antes de adoptar un modelo en produccion.
- Servidor HTTP de bajo coste con multiples peticiones: `-np 4` y `-sm tensor` permiten atender hasta 4 peticiones concurrentes repartiendo capas entre dos tarjetas, util en equipos compartidos de laboratorio.
- Evaluacion de decodificacion especulativa MTP: el tag `mtp` y la cabeza de borrador sirven para medir el impacto de la especulacion en tasas de escritura (de 47,5 a 64,2 tokens/s) sobre GPUs con poca memoria de banda.
- Despliegue con cache KV reducida: la cache en IQ4_NL para K/V mantiene el consumo de VRAM bajo con contexto de 8192, adecuado para chats largos en 32 GB totales de VRAM.

## Benchmarks y rendimiento

Divergencia KL (KLD) frente al modelo sin cuantizar en BF16 (menor es mejor; 0 = mismas probabilidades del siguiente token), con contexto 8192 y cache K/V en IQ4_NL:

| Texto | Tokens | Archivo antiguo, media | Este archivo, media | Cambio | Mediana | Misma primera eleccion |
|---|---|---|---|---|---|---|
| Chats reales | 20475 | 0,1107 | 0,0832 | -25 % | 0,0073 | 93,0 % |
| Codigo | 24570 | 0,0130 | 0,0124 | -5 % | 0,0005 | 97,1 % |
| Wikipedia | 8190 | 0,0149 | 0,0161 | +8 % | 0,0057 | 94,7 % |

Rendimiento (un chat, prompt de ~7650 tokens, 400 tokens generados con la cabeza de borrador, mediana de tres respuestas tras arranque limpio):

| Tarjetas | Lectura | Escritura |
|---|---|---|
| 2 x Quadro P6000 (24 GB, overclock) | 641 tokens/s | 64,2 tokens/s |
| 2 x Quadro P5000 (16 GB, overclock) | 521 tokens/s | 47,5 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal pesa 15,5 GB y el proyector 0,5 GB; con cache K/V en IQ4_NL, el autor indica que cabe en dos tarjetas de 16 GB (2 x Quadro P5000).
- GPU recomendadas: NVIDIA Pascal exclusivamente. Quadro P6000 (24 GB) y P5000 (16 GB) son las configuraciones medidas; tambien se orienta a GTX 10-series y Tesla P-series.
- Cabe en GPU de consumo: si, en tarjetas GTX 10-series con VRAM suficiente, aunque el reparto de capas con `-sm tensor` esta pensado para dos tarjetas. No se documentan pruebas en una sola GTX 1080 Ti (11 GB).
- Opciones de despliegue: `llama-server` del fork `llama.cpp-pascal` (obligatorio); no esta probado con llama.cpp original. Opciones recomendadas en el ejemplo: `-ngl 99 -sm tensor --fit on -c 0 -np 4 --spec-type draft-mtp --port 8080`.
- Latencia y throughput: 641 tokens/s de lectura y 64,2 tokens/s de escritura en 2 x P6000; 521 y 47,5 tokens/s en 2 x P5000. El autor advierte que la velocidad de escritura depende del texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Alex-CT/Qwen3.8-27B-Pascal-GGUF` | 27,7B | No disponible (benchmarks a 8192) | IQ4_XS + Q8_0, para Pascal | Apache-2.0 | GGUF en HF, requiere llama.cpp-pascal |
| Archivo antiguo `t56gu` (8 dic.) | 27,7B | 8192 en benchmarks | GGUF (variante previa) | Apache-2.0 | Suscrito por este archivo; KLD media 0,1107 en chats |
| `Qwen/Qwen3.8-27B` (base) | 27,7B | No disponible | BF16 | Apache-2.0 | HF; no ejecutable en 32 GB de Pascal sin cuantizar |

No hay datos en la informacion proporcionada sobre otros modelos cuantizados comparables (por ejemplo, otra cuantizacion de Qwen3.8-27B para CUDA moderna) ni sobre modelos de la misma categoria para Pascal.

## Limitaciones y advertencias

- Dependencia estricta del fork `llama.cpp-pascal`: no esta hecho ni probado con llama.cpp original; los kernels DP4A y la cabeza de borrador pueden no funcionar en otras builds.
- El rendimiento medido emplea tarjetas overclockeadas; en configuraciones de serie las cifras de 47,5-64,2 tokens/s de escritura pueden ser inferiores.
- Los datos de KLD muestran un empeoramiento del +8 % en Wikipedia respecto al archivo antiguo, aunque mejora un 25 % en chats reales y un 5 % en codigo; la media KLD puede inflarse por unos pocos tokens atipicos (el propio autor recomienda mirar la mediana).
- No se han declarado los idiomas soportados en la model card; no se puede garantizar cobertura multilingue concreta.
- No hay datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- La capacidad multimodal requiere cargar el proyector mmproj; sin el, la entrada de imagen no funciona.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B, del que solo se indica que es Apache-2.0 en este repositorio.
- Con 865 descargas y 0 likes, el archivo tiene poca validacion comunitaria; la fecha de actualizacion (27 de diciembre de 2026) es posterior a su creacion, por lo que puede haber cambiado sin documentarse.

## Enlaces

- Hugging Face: https://huggingface.co/Alex-CT/Qwen3.8-27B-Pascal-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de llama.cpp para Pascal: https://github.com/AlexSkellington/llama.cpp-pascal
