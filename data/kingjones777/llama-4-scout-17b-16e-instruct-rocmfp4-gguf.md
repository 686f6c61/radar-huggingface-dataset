# kingjones777/Llama-4-Scout-17B-16E-Instruct-ROCmFP4-GGUF

## Resumen

Llama-4-Scout-17B-16E-Instruct-ROCmFP4-GGUF es una cuantizacion a 4 bits del modelo multimodal Llama 4 Scout de Meta (109B parametros totales, 17B activos, arquitectura MoE con 16 expertos y vision), publicada por el usuario kingjones777 y optimizada especificamente para GPUs AMD con arquitectura gfx1151, es decir, el Ryzen AI MAX+ 395 (Strix Halo). El archivo GGUF ocupa 56,98 GiB con 4,54 bits por peso de media y utiliza un tipo de tensor propietario, `Q4_0_ROCMFP4_COHERENT` (ftype 102), que solo reconoce el fork `charlie12345/ROCmFPX` de llama.cpp.

La relevancia de esta ficha esta en que permite ejecutar un modelo Mixture-of-Experts de 109B parametros en un equipo consumer AMD con memoria unificada, algo que con cuantizaciones estandar no cabe en esos entornos. La model card reporta 17,72 tok/s en decodificacion sobre un Ryzen AI MAX+ 395 con contexto de 4096 tokens, y advierte de que el llama.cpp oficial no puede cargar el archivo y de que la atencion flash debe desactivarse (`-fa off`) porque rompe la ruta de vision en gfx1151.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 48 capas, hidden 5120, 16 expertos con 1 activo por token; vision con patch 14 |
| Parametros totales | 107.769.861.184 (~109B) segun metadatos del Hub |
| Parametros activos | 17B (17B-16E) |
| Longitud de contexto | Contexto nativo de Llama 4 Scout; probado en esta build a 4096 tokens |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso, dos escalas por 32 pesos) para expertos, shared experts y atencion; Q6_K para output head y token embedding; FP32 para routers, norms y scales; media 4,54 BPW |
| Idiomas soportados | Ingles (tag `en` en el Hub) |
| Licencia | Llama 4 Community License (campo `license: other`, `license_name: llama4`) |
| Formato de pesos | GGUF (628 tensores, 480 en `q4_0_rocmfp4`); archivo principal 56,98 GiB (61.182.279.392 bytes); `mmproj-BF16.gguf` de 1,75 GB para vision |

## Arquitectura y entrenamiento

La base es Llama 4 Scout, un modelo Mixture-of-Experts multimodal de Meta con 109B parametros totales, 17B activos y 16 expertos de los que se activa uno por token. La arquitectura declarada en la cabecera del GGUF tiene 48 capas, dimension oculta 5120 y un projector de vision con patch de 14. No se dispone de datos detallados de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada; la model card se centra exclusivamente en el proceso de cuantizacion.

El proceso de cuantizacion parte del GGUF BF16 de Unsloth (200,8 GiB, 5 shards, verificado byte a byte contra el Hub), no de una reconversion propia ni de una recuantizacion. La receta emplea `--output-tensor-type q6_K --token-embedding-type q6_K` junto al tier `Q4_0_ROCMFP4_COHERENT` (102), lo que protege la LM head y el embedding a 6 bits mientras los tensores masivos (expertos, shared experts y atencion) van a ROCmFP4, un formato de 4,5 bits por peso con dos escalas por cada 32 pesos disenado para GPUs AMD. El archivo resultante no incluye cabezales MTP, EAGLE ni nextn, por lo que no hay decodificacion especulativa disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas basicas: la model card verifica 17x23 = 391, capital de Japon = Tokio y 366 dias en 2024.
- Comprension de imagenes (pipeline `image-text-to-text`) con el `mmproj-BF16.gguf` incluido: identifica color, forma y disposicion espacial en imagenes de 256x256.
- Soporte de cuantizacion especializada para AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo).
- Etiquetas think del modelo base (capacidad de razonamiento explícita heredada de Llama 4 Scout Instruct; no evaluada en esta build).
- Capacidad multimodal heredada del base, con la restriccion practica de que las imagenes grandes (512x512) fallan en esta build.

## Casos de uso

- Prototipado local de asistentes multimodales en AMD: cualquier desarrollador con un Ryzen AI MAX+ 395 puede levantar un servidor compatible con la API de OpenAI usando el fork ROCmFPX y obtener decodificacion de ~17,7 tok/s, suficiente para pruebas interactivas sin GPU dedicada.
- Analisis de imagenes pequenas en local: clasificacion de iconos, capturas, miniaturas o diagramas de hasta ~256x256 (color, forma y layout) sin enviar datos a la nube; adecuado para pipelines de catalogado o verificacion visual.
- Investigacion sobre cuantizacion en VRAM unificada: permite medir calidad y velocidad de un MoE de 109B en un chip consumer con 4,54 BPW; util para estudios comparativos frente a cuantizaciones Q4_0 estandar.
- Pruebas de integracion de llama.cpp en hardware AMD: el modelo sirve como caso de prueba de ftype 102 y de la ruta de vision con `-fa off` en gfx1151.
- Generacion de texto y resumen en ingles en entornos sin conexion: consultas de razonamiento, preguntas factuales y resumenes con contexto corto (~4096 tokens) en una maquina de escritorio.
- Docencia y laboratorios: permite ilustrar en un aula o laboratorio el funcionamiento discontinuo de un MoE real (16 expertos, 1 activo) sin requerir un cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos medidos por el autor son operativos:

| Metrica | Valor | Condiciones |
|---|---|---|
| Decodificacion | 17,72 tok/s (mediana de 3: 17,69 / 17,72 / 17,74) | Ryzen AI MAX+ 395, gfx1151, ROCm, `-ngl 999 -c 4096 -fa off -fit off --mmproj`, equipo ocioso |
| Carga del modelo | 48 s en frio, 22 s en caliente | Mismo entorno |
| Correctitud | 17x23 = 391 correcto, capital de Japon = Tokio, dias en 2024 = 366 | `max_tokens: 1024` |
| Vision 256x256 | Correcto (color, formas y fondo) | `-fa off` y `mmproj` BF16 |
| Vision 512x512 | Falla con `failed to encode image slice` y el servidor cae | Misma configuracion |
| Perplejidad | No realizada | No hay A/B de calidad contra el BF16 fuente |
| Tool calling | No evaluado | - |

## Requisitos de hardware

- VRAM/memoria unificada: 56,98 GiB para el GGUF principal mas 1,75 GB del `mmproj`, lo que exige un equipo con al menos ~64 GB de memoria unificada; el Ryzen AI MAX+ 395 con 128 GB es el hardware de referencia.
- GPU objetivo: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El tipo de tensor ftype 102 solo existe en el fork `charlie12345/ROCmFPX`; el llama.cpp oficial reporta `invalid ggml type`.
- Consumer GPU: encaja en soluciones de memoria unificada comodas (Strix Halo), pero no en GPUs consumer con 8-24 GB de VRAM dedicada; un MoE de 109B a ~4,5 BPW no cabe en esas tarjetas.
- Opciones de despliegue: fork ROCmFPX de llama.cpp (obligatorio); no compatible con Ollama, vLLM ni TGI sin reconversion previa a un formato soportado.
- Flags de arranque obligatorios: `-fa off` (la atencion flash rompe la ruta de vision en gfx1151) y `--mmproj` para vision.
- Latencia y throughput: ~17,72 tok/s de generacion y 48 s de carga en frio sobre Strix Halo. Sin cabezal de draft, no hay aceleracion por decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-4-Scout-17B-16E-ROCmFP4 GGUF) | 109B total / 17B activos | Probado a 4096 | 17,72 tok/s en Ryzen AI MAX+ 395 | Llama 4 Community License | Solo Hugging Face, requiere fork ROCmFPX |
| Llama-4-Scout-17B-16E-Instruct BF16 (Meta) | 109B total / 17B activos | Contexto nativo completo | ~200,8 GiB en BF16, no cabe en consumer | Llama 4 Community License | Hub de Meta, formato original |
| Llama-4-Scout GGUF BF16 de Unsloth (fuente) | 109B total / 17B activos | No probado en esta ficha | No medido | Llama 4 Community License | Hub de Unsloth, 5 shards |
| Cuantizaciones Q4_0 estandar de Llama 4 Scout | 109B total / 17B activos | Depende de la build | No comparado en esta ficha | Llama 4 Community License | Depende del publicador |

Los datos comparativos de calidad (perplejidad, MMLU, tool calling) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- **Incompatibilidad con llama.cpp oficial**: el ftype 102 (`Q4_0_ROCMFP4_COHERENT`) solo lo carga el fork ROCmFPX; los comandos "Use this model" autogenerados por el Hub no funcionan.
- **Atencion flash rota en vision**: es obligatorio `-fa off`; con la atencion flash activada, la ruta multimodal falla en gfx1151.
- **Vision limitada a imagenes pequenas**: con 512x512 el servidor cae con `failed to encode image slice`; hay que redimensionar a ~256x256 o menos antes de enviar imagenes.
- **Sin decodificacion especulativa**: no hay cabezales MTP, EAGLE ni nextn; no existe el ahorro que ofrece esa tecnica.
- **Evaluacion incompleta**: no hay perplejidad, no hay A/B contra el BF16 fuente, no hay pruebas de contexto largo ni de tool calling; la vision solo se probo con imagenes sinteticas.
- **Idioma**: el tag de idioma es solo ingles; el soporte multilingue no esta verificado en esta build.
- **Contexto reducido en la practica**: la medicion se hizo a 4096 tokens; no hay evidencia empirica de que el contexto nativo de Scout funcione con este archivo.
- **Licencia**: hereda la Llama 4 Community License, con sus condiciones de uso comercial y atribucion; no es una licencia permisiva tipo Apache o MIT.
- **Riesgo de alucinacion**: inherente al modelo base; sin bench de calidad en esta cuantizacion, no se puede acotar su impacto frente al BF16.
- **Trabajo experimental**: autor individual, 0 likes, 354 descargas y fecha de actualizacion reciente; no es una build mantenida por Meta ni por un laboratorio estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kingjones777/Llama-4-Scout-17B-16E-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct
- Fork de llama.cpp necesario: https://github.com/charlie12345/ROCmFPX
