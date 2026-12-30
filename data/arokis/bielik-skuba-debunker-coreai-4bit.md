# Arokis/bielik-skuba-debunker-coreai-4bit

## Resumen

`Arokis/bielik-skuba-debunker-coreai-4bit` es un artefacto de investigacion que consiste en una exportacion cuantizada a 4 bits del adaptador PEFT Skuba Debunker fusionado sobre el modelo base `speakleash/Bielik-11B-v3.2-Instruct`, un modelo de 11B parametros orientado a polaco e ingles. El paquete se distribuye en formato Apple Core AI (`.aimodel`) para su ejecucion en iOS y macOS 27 o superiores mediante el runtime `CoreAILM`.

El objetivo del export es probar si una compresion de 4 bits con granularidad de grupo 32 y la proyeccion de salida `lm_head` protegida en FP16 resuelve los fallos de generacion observados en una variante previa de 2 bits (que producia cadenas de digitos en lugar de texto). El modelo esta orientado a tareas de fact-checking y debunking (verificacion de afirmaciones y refutacion de desinformacion), pero el autor lo declara explicitamente como no cualificado ni medido en dispositivo.

Es relevante como referencia tecnica de compresion de modelos para dispositivos Apple y como ejemplo de trazabilidad de artefactos cuantizados (digests SHA-256, contrato de descarga, linaje de pesos), no como modelo listo para produccion en fact-checking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Bielik-11B-v3.2-Instruct), exportada como grafo dinamico Core AI (`main` + `prefill`) |
| Parametros totales | ~11B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (contexto de grafo); KV cache de traza: 256 |
| Tipos de cuantizacion | Palettizacion k-means 4-bit por grupo de canal, group size 32; embeddings y `lm_head` en FP16 sin comprimir; tasa efectiva ~4,3 bits/parametro |
| Idiomas soportados | Polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (grafo MLIR, `main.mlirb` de 5.982.603.362 bytes); no es safetensors, GGUF, MLX ni PyTorch |

## Arquitectura y entrenamiento

El modelo deriva de `speakleash/Bielik-11B-v3.2-Instruct`, un transformer decoder-only de ~11B parametros. Sobre el se aplico un adaptador PEFT (revision `90dd851fa62c7543fae60d86992cb5e6464881d6`) publicado por Arokis como `Arokis/bielik-skuba-debunker`, que se fusiono en un checkpoint BF16 (`hf-fused-90dd851f`). Posteriormente se exporto a Apple Core AI con el driver `export_dynamic_skuba_4bit_g32_headfp16.py` (sha256 `d2397ffeb68e4eb9efe963a975318fa868035dead0de65baa6f7c5a3a956b99d`).

La exportacion produce un grafo dinamico con dos funciones (`main` y `prefill`), computo en FP16, contexto de 16384 tokens y KV cache de traza fijada a 256. La cuantizacion palettiza 250 tensores mediante k-means 4-bit por grupo de canal (group size 32), dejando embeddings y `lm_head` sin comprimir por exclusion explicita en `module_name_configs`. No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni el dataset del adaptador Skuba; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto en polaco e ingles con contexto efectivo de hasta 16384 tokens.
- Tareas de verificacion de afirmaciones y refutacion de desinformacion (fact-checking y debunking), objetivo declarado del adaptador Skuba.
- Inferencia en dispositivo mediante runtime Apple Core AI (`CoreAILM`) en iOS y macOS 27 o superiores.
- Carga bajo contrato de descarga con `manifest.json`, verificacion de tamano y SHA-256 de cada fichero.
- No se declaran capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito. La model card no menciona etiquetas think ni modo de pensamiento.

## Casos de uso

- Verificacion de afirmaciones en aplicaciones moviles: el modelo puede ejecutarse en dispositivo dentro de una app de iOS o macOS que reciba texto en polaco o ingles y devuelva una evaluacion de veracidad o una refutacion, aprovechando el contexto de 16384 tokens para incluir afirmacion, contexto y evidencia.
- Prototipos de moderacion de contenido en polaco: integracion como filtro local para detectar afirmaciones potencialmente falsas antes de publicar comentarios o articulos, sin enviar datos a servidores externos.
- Investigacion sobre compresion de modelos para Apple Silicon: servir como referencia reproducible para evaluar el impacto de palettizacion 4-bit group 32 con `lm_head` protegido frente a variantes 2-bit.
- Evaluacion de exportaciones Core AI: banco de pruebas para validar el pipeline `export_dynamic_skuba_4bit_g32_headfp16.py`, verificando digests y conformidad de descriptor antes de medir calidad en dispositivo.
- Clasificacion y etiquetado offline de textos en polaco: uso en pipelines de anotacion donde la privacidad obliga a procesar localmente en un iPhone o Mac.
- Auditoria de trazabilidad de artefactos: ejemplo de contrato de descarga con manifiesto y hashes para distribuir modelos verificables en entornos etiquetados como `research-artifact`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha medido la calidad de generacion en dispositivo, ni la paridad numerica frente al checkpoint PyTorch fusionado, ni el throughput.

## Requisitos de hardware

- VRAM/RAM: el bundle ocupa 5.984.613.352 bytes (~6,0 GB) en disco, con `main.mlirb` de ~5,98 GB; la carga en memoria en Apple Silicon requiere al menos esa huella mas el KV cache para 16384 tokens (tamano no especificado).
- Plataformas: Apple Core AI en iOS 27 o macOS 27 o superiores; no es cargable en GPU NVIDIA, CPU x86 ni entornos Hugging Face estandar.
- GPU recomendadas: no aplica en el sentido habitual; el destino es Apple Silicon (iPhone, iPad, Mac). No hay datos de compatibilidad o rendimiento en chips concretos.
- Consumer GPU: no compatible con GPUs de consumo convencionales (RTX, A100, H100) porque el formato `.aimodel` no lo admiten `transformers`, llama.cpp, MLX, vLLM ni Ollama.
- Opciones de despliegue: exclusivamente el runtime `CoreAILM` de Apple, cargando el bundle con `LanguageModelBundle(at:)` tras descargar y verificar los ficheros del manifiesto.
- Latencia y throughput: no disponibles; el autor indica que no hay mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Arokis/bielik-skuba-debunker-coreai-4bit` | ~11B | 16384 | No medida en dispositivo | Apache-2.0 | Core AI (`.aimodel`) |
| `speakleash/Bielik-11B-v3.2-Instruct` | ~11B | no disponible en la informacion proporcionada | No disponible | Apache-2.0 | Hugging Face, formatos estandar |
| `Arokis/bielik-skuba-debunker` (adaptador PEFT) | adaptador sobre 11B | heredado del base | No disponible | Apache-2.0 | Hugging Face |

La comparativa de rendimiento frente a alternativas no puede establecerse porque no hay benchmarks publicados ni mediciones en dispositivo de esta variante.

## Limitaciones y advertencias

- Artefacto de investigacion no cualificado: no hay evaluacion de calidad, paridad numerica contra el checkpoint fusionado ni medicion en dispositivo; no debe tratarse como un verificador de hechos fiable en produccion.
- No es un checkpoint de uso general: los bytes `.aimodel` solo los carga Apple Core AI; `transformers`, llama.cpp, MLX, vLLM y Ollama no pueden abrirlos.
- La cuantizacion de 4 bits palettizada introduce degradacion potencial de calidad; la propia model card advierte que un modelo de 11B en polaco comprimido para movil no es un oraculo de fact-checking.
- La variante previa de 2 bits fallaba generando cadenas de digitos en lugar de texto, lo que indica fragilidad del pipeline de compresion; la presente variante no ha sido validada aun.
- Integridad sin firma criptografica: la verificacion depende de los digests SHA-256 listados en `manifest.json`; la metadata del bundle esta escrita a mano y la resolucion de funciones depende de convenciones del runtime.
- Cobertura limitada a polaco e ingles; no hay informacion sobre sesgos, tasas de alucinacion ni comportamiento fuera de esos idiomas.
- Licencia Apache-2.0 heredada, con atribuciones a SpeakLeash/ACC Cyfronet AGH y a los autores del adaptador Skuba; conviene revisar obligaciones de atribucion antes de reutilizar pesos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arokis/bielik-skuba-debunker-coreai-4bit
- Modelo base con adaptador: https://huggingface.co/Arokis/bielik-skuba-debunker
- Modelo upstream: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Descarga del manifiesto: https://huggingface.co/Arokis/bielik-skuba-debunker-coreai-4bit/resolve/main/manifest.json
