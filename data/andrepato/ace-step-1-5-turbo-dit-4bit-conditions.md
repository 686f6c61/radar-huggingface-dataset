# andrepato/ACE-Step-1.5-turbo-dit-4bit-conditions

## Resumen

ACE-Step 1.5 turbo DiT 4-bit (half conditions) es un recorte del paquete cuantizado a 4 bits del modelo de generacion texto-a-audio ACE-Step 1.5 turbo, en su variante DiT (Diffusion Transformer), publicado por el usuario andrepato en Hugging Face. No es un modelo entrenado desde cero, sino una particion derivada del bundle `andrepato/ACE-Step-1.5-turbo-dit-4bit` pensada para el tier de movil de SongSpike (Build 29): contiene exclusivamente los tensores que consume la fase de condiciones del flujo "one-tap" (texto a musica), sin modificar ningun tensor respecto al original.

La motivacion del split es de memoria: el loader del motor evalua todos los tensores de un bundle y su contrato de claves prohibe cargas parciales, por lo que el paquete completo de 2.617 MB permanecia residente en la etapa de carga del DiT (aproximadamente 2,85-2,95 GB con baseline), por encima del limite de unos 2.462 MB por aplicacion de un iPhone de 4 GB. Al separar condiciones y decoder en dos mitades que nunca coexisten en memoria, los picos estimados bajan a 1,66-1,78 GB en la fase de condiciones y 1,2-1,35 GB en la fase de denoise.

El modelo se distribuye en formato MLX safetensors con 713.406.022 parametros de pesos completos segun los metadatos del Hub, un tamano de repositorio de 1,4 GB y licencia MIT. Su relevancia es acotada pero concreta: demuestra una tecnica de particionado de bundles cuantizados para encajar modelos generativos de audio en memoria de movil, y sirve como pieza de un pipeline de generacion musical en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de ACE-Step 1.5 turbo, cuantizado a 4 bits; esta mitad contiene encoder de condiciones, detokenizer de audio-tokens y proyeccion de salida FSQ |
| Parametros totales | 713.406.022 (metadatos del Hub; el bundle fuente completo es mayor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (pre-cuantizado; bloque de cuantizacion incluido en config.json) |
| Idiomas soportados | no disponible (pipeline texto-a-audio; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); `model.safetensors` de 1.426.833.681 B, mas `silence_latent.safetensors` y `config.json` |
| Libreria | mlx |
| Pipeline | text-to-audio |
| Tamano del repositorio | 1,4 GB |
| Descargas / likes | 10 / 0 |
| Fecha de creacion / actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

Esta mitad corresponde al componente de condiciones de un modelo de difusion sobre transformer (DiT) para generacion de audio y musica, en la variante turbo de ACE-Step 1.5 y cuantizado a 4 bits. Incluye tres grupos de tensores: `encoder.*` (encoder de condiciones con proyector de letra, timbre y texto), `detokenizer.*` (detokenizer de audio-tokens usado para las pistas del LM) y `tokenizer.quantizer.*` (proyeccion de salida FSQ que emplea la ruta de hints). Se excluyeron del catalogo de movil `tokenizer.attention_pooler.*` y `tokenizer.audio_acoustic_proj.*` (210.011.136 B), que solo se usan en las rutas de cover/edit y permanecen en el bundle completo del tier iPad.

No se ha realizado ningun entrenamiento ni ajuste en esta publicacion: todos los tensores son identicos byte a byte a los del bundle fuente `andrepato/ACE-Step-1.5-turbo-dit-4bit` (sha256 `f482564d4cff91dfad1638a30598f8bee65dc4ef5473ed8ca6dcb2230a4081fa`), verificado mediante comparacion completa de los 172 tensores en el momento del split. La particion se produjo offline con MLX (Python, CPU) mediante el script `split_bundle.py`. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de audio y musica a partir de texto (pipeline text-to-audio) en la ruta "one-tap" de texto a musica.
- Codificacion de condiciones multimodales: letra, timbre y texto a traves del encoder de condiciones.
- Detokenizacion de audio-tokens para las pistas de hints del modelo de lenguaje.
- Proyeccion de salida FSQ para la ruta de hints.
- No soporta, en esta mitad, las rutas de cover o edicion de audio, que requieren el bundle completo (tier iPad).
- Soporte de tool calling, function calling y agentes: no disponible; el modelo es un generador de audio, no un LLM conversacional.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking, vision o audio de entrada: no disponible.

## Casos de uso

- Generacion de musica en dispositivo movil: esta mitad permite cargar solo las condiciones en un iPhone de 4 GB (pico estimado de 1,66-1,78 GB frente al limite de unos 2.462 MB por aplicacion), generando una pista a partir de texto sin exceder la memoria disponible.
- Pipeline de dos fases en produccion: el motor carga condiciones, evalua, libera y despues carga el decoder para el denoise (pico estimado de 1,2-1,35 GB), de modo que ambos componentes nunca coexisten en memoria; util para aplicaciones con presupuesto de RAM estricto.
- Prototipado de funcionalidades texto-a-musica en macOS o iOS con MLX: al estar en formato MLX safetensors con libreria `mlx`, se integra directamente en el stack de Apple Silicon sin conversion adicional.
- Evaluacion y benchmarking de tecnicas de particionado de bundles cuantizados: sirve como referencia reproducible (hashes sha256 por fichero, comparacion de 172 tensores) para estudiar como reducir el pico de memoria sin alterar los pesos.
- Aplicaciones de creacion musical asistida en el tier de movil de SongSpike (Build 29): es la pieza de condiciones del flujo one-tap del catalogo de telefono, mientras que las rutas de cover y edicion quedan en el bundle completo del iPad.
- Investigacion sobre cuantizacion a 4 bits de modelos de difusion para audio: permite comparar la calidad de generacion de la variante 4-bit frente al bundle de mayor precision en tareas de texto a musica.
- Integracion en demos o prototipos de generacion de audio bajo licencia MIT: la licencia permisiva facilita su uso en productos comerciales y en repositorios de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 1,66-1,78 GB en la fase de condiciones y de 1,2-1,35 GB en la fase de denoise, segun las estimaciones de la model card para el tier de movil.
- GPU recomendadas: no disponible; el modelo esta en formato MLX, orientado a Apple Silicon (iPhone, iPad, Mac). No se indican modelos concretos de GPU NVIDIA.
- Cabe en GPU de consumo: no hay datos para GPU de consumo; el objetivo declarado es un iPhone de 4 GB con limite de unos 2.462 MB por aplicacion.
- Opciones de despliegue: libreria `mlx`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible.
- Tamano en disco: repositorio de 1,4 GB; `model.safetensors` de 1.426.833.681 B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ACE-Step 1.5 turbo DiT 4-bit conditions (este) | 713.406.022 | no disponible | MLX safetensors 4-bit | MIT | Mitad de condiciones del bundle; pico 1,66-1,78 GB |
| ACE-Step 1.5 turbo DiT 4-bit (bundle completo) | no disponible (mayor) | no disponible | MLX safetensors 4-bit | MIT | Bundle de 2.617 MB; pico 2,85-2,95 GB; incluye rutas cover/edit |
| ACE-Step 1.5 turbo DiT 4-bit decoder | no disponible | no disponible | MLX safetensors 4-bit | MIT | Otra mitad del split; pico 1,2-1,35 GB en denoise |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Esta mitad no es un modelo autonomo: solo contiene los tensores de la fase de condiciones y necesita la mitad decoder (`andrepato/ACE-Step-1.5-turbo-dit-4bit-decoder`) para completar la generacion.
- No soporta las rutas de cover ni de edicion de audio: los tensores `tokenizer.attention_pooler.*` y `tokenizer.audio_acoustic_proj.*` fueron excluidos del catalogo de movil y solo estan en el bundle completo.
- El loader del motor evalua todos los tensores del bundle y prohibe cargas parciales, por lo que el beneficio de memoria depende de que el motor respete el orden condiciones -> evaluar -> liberar -> decoder.
- Cuantizacion a 4 bits: no hay datos publicados sobre la degradacion de calidad respecto al modelo sin cuantizar.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un modelo generativo de audio, la salida puede no corresponder fielmente a la descripcion textual, pero no se aportan datos.
- Idiomas soportados: no disponible; no se declara cobertura linguistica para las letras o el texto de condicionamiento.
- Restricciones de licencia: MIT, permisiva para uso comercial; el NOTICE del bundle fuente documenta la procedencia y debe conservarse.
- Uso en produccion: las estimaciones de memoria son aproximadas y corresponden a un dispositivo concreto (iPhone de 4 GB, Build 29 de SongSpike); no hay datos de latencia ni de throughput.
- Fecha de creacion en el Hub: 2026-12-17; el modelo tiene 10 descargas y 0 likes, por lo que no hay validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit-conditions
- Bundle fuente (mitad completa): https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit
- Mitad decoder: https://huggingface.co/andrepato/ACE-Step-1.5-turbo-dit-4bit-decoder
