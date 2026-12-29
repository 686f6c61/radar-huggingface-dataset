# MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic

## Resumen

Mockingbird es un experimento de investigacion que demuestra la esteganografia de modelos de lenguaje dentro de carpetas de audio ambiental. El autor, MouseWurX, ha ocultado los pesos de Qwen2.5-0.5B-Instruct (cuantizados en GGUF Q4_K_M, 397,8 MB) dentro de 380 pistas de audio sintetizado ("Gray Noise": lluvia, arroyos, viento, cascadas, truenos) y una imagen de portada de 3000×2000 que contiene el indice autodescriptivo. No existe ningun archivo de modelo visible: el cargador reconstruye el GGUF byte a byte a partir de las muestras de audio y lo ejecuta con llama.cpp.

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros con 32.000 tokens de contexto nativo, fine-tuneado para instrucciones. La relevancia de esta ficha no reside en el modelo base, sino en la tecnica de ocultacion: la sintesis de portadora (cover synthesis) logra una expansion de solo 1,66× frente a los 7-8× tipicos de la esteganografia en imagenes, generando los 660 MB de medios en 10,1 minutos con 14 nucleos de CPU. La reconstruccion es exacta (verificada por SHA-256) y esta pensada como prueba de concepto academica, no como mecanismo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) |
| Parametros totales | 0,5 mil millones (500M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (nativo del modelo base); el ejemplo de carga usa n_ctx=1024 |
| Tipos de cuantizacion | Q4_K_M (GGUF); el cargador soporta cualquier GGUF valido de llama.cpp |
| Idiomas soportados | Ingles (tag de la model card: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF Q4_K_M (397,8 MB) oculto en 380 pistas de audio + 1 imagen JPEG 3000×2000 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion de causalidad estandar, entrenado por Alibaba Qwen con datos multilingues (aunque la ficha declara solo ingles) y ajustado con instrucciones y preferencias (RLHF/DPO segun la documentacion publica de Qwen2.5). No se han publicado en esta informacion detalles adicionales sobre el entrenamiento del modelo base.

La innovacion tecnica de esta ficha no esta en el entrenamiento, sino en el empaquetado esteganografico. Los pesos GGUF se codifican en las muestras de audio mediante un codificador aritmetico que sintetiza audio ambiental natural (lluvia, arroyos, viento) cuyas muestras son los bytes del modelo. El indice que permite la reconstruccion se guarda en una imagen JPEG de portada. La reconstruccion es byte-exacta (SHA-256 verificado) y el cargador escribe el GGUF en RAM (`/dev/shm` en Linux) o en un archivo temporal que se borra tras la carga en macOS y Windows, de modo que ningun archivo de modelo persiste en disco. El articulo asociado, "The Grayman — Concealing a Language Model Inside an Ordinary Media Folder", describe la tecnica en detalle.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones (modelo Instruct).
- Generacion de codigo simple y matematicas elementales, limitadas por el tamano de 0,5B.
- Soporte de chat multi-turno mediante el formato de mensajes de Qwen (roles user/assistant/system).
- Capacidad de tool calling: no disponible en la informacion proporcionada para este fine-tune.
- Capacidad de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: el propio empaquetado esteganografico (reconstruccion byte-exacta desde audio e imagen), que es la caracteristica diferencial del repositorio.

## Casos de uso

- Demostracion academica de esteganografia de modelos: investigar la viabilidad de ocultar pesos de redes neuronales en medios cotidianos sin archivos de modelo visibles, usando este repositorio como caso reproducible con verificacion SHA-256.
- Pruebas de deteccion de portadoras sinteticas: entrenar clasificadores que distingan audio "Gray Noise" sintetizado de grabaciones de campo reales, para evaluar la detectabilidad de la tecnica (el propio autor reconoce que un detector entrenado podria distinguirlos).
- Investigacion sobre planificacion de tamano de portadora: comparar la expansion de 1,66× de la sintesis de audio frente a los 7-8× de la esteganografia en imagenes, usando los datos medidos (660 MB de medios para 397,8 MB de modelo).
- Estudio de canales encubiertos en entornos con politicas restrictivas de archivos: analizar como un cargador puede reconstruir un modelo en RAM (`/dev/shm`) sin dejar archivos persistentes, y evaluar implicaciones de seguridad y cumplimiento.
- Evaluacion de llama.cpp con modelos reconstruidos en memoria: probar el flujo `reconstruct -> Llama(model_path=scratch) -> create_chat_completion` para validar que un modelo oculto se ejecuta igual que un GGUF convencional.
- Educacion en seguridad de la informacion: usar el repositorio como ejemplo practico de que "ocultar no es cifrar", mostrando que cualquiera con la carpeta y la herramienta open source puede recuperar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas del proceso de empaquetado y reconstruccion:

| Metrica | Valor |
|---|---|
| Tamano del modelo GGUF (Q4_K_M) | 397,8 MB |
| Tamano total de medios (audio + imagen) | 660 MB |
| Factor de expansion | 1,66× |
| Tiempo de generacion | 10,1 minutos en 14 nucleos de CPU |
| Tiempo de reconstruccion (sin descarga) | ~3 minutos |
| Verificacion de integridad | SHA-256 byte-exacta |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5-1 GB para el GGUF Q4_K_M de 397,8 MB, dependiendo de la longitud de contexto configurada (el ejemplo usa n_ctx=1024).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, incluso integradas).
- Opciones de despliegue: llama.cpp / llama-cpp-python (el flujo documentado), y en teoria cualquier runtime que acepte GGUF una vez reconstruido el archivo. El repositorio incluye una app de escritorio `code/Grayman.pyw` con Tkinter.
- Dependencias: `numpy`, `pillow`, `jpeglib`, `numba` para la reconstruccion, y `llama-cpp-python` para la inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Empaquetado | Disponibilidad |
|---|---|---|---|---|---|
| Mockingbird-Qwen2.5-0.5B-Mimic | 0,5B | 32.000 | Apache 2.0 | GGUF oculto en audio + imagen | Hugging Face (0 descargas, 1 like) |
| Dither-SmolLM2-135M-Mimic (mismo autor) | 135M | no disponible | no disponible | GGUF oculto en fotos | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.000 | Apache 2.0 | GGUF/safetensors convencional | Hugging Face, ampliamente usado |
| bartowski/Qwen2.5-0.5B-Instruct-GGUF | 0,5B | 32.000 | Apache 2.0 | GGUF convencional | Hugging Face |

La diferencia clave frente a los modelos base es el empaquetado esteganografico; en capacidades de inferencia, Mockingbird es equivalente a Qwen2.5-0.5B-Instruct Q4_K_M.

## Limitaciones y advertencias

- La ocultacion no es cifrado: cualquiera con la carpeta y la herramienta open source puede recuperar el modelo. Debe tratarse como ofuscacion, no como seguridad. La ruta de sintesis de audio de esta prueba de concepto no admite frase de contrasena (soportada en el empaquetado de fotos, planificada aqui).
- La calidad de la sintesis es una prueba de concepto: el generador ambiental es simple y un detector entrenado con grabaciones de campo reales podria distinguir el "Gray Noise" sintetico del audio genuino.
- El modelo sigue siendo cuantificado, no invisible: el articulo incluye mediciones de detectabilidad y una tabla de planificacion de tamano de portadora.
- Riesgo de alucinacion: inherente a un modelo de 0,5B; no es adecuado para tareas que requieran precision factual alta.
- Limitacion de idioma: solo ingles segun la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proposito declarado es investigacion y demostracion; el autor no ofrece garantias.
- Caveat de produccion: el repo tiene 0 descargas y 1 like, y el pipeline no esta disponible; no hay evidencia de uso en produccion ni de mantenimiento.
- En Windows y macOS el modelo se escribe temporalmente en el directorio temp del sistema antes de cargarse, por lo que durante la carga si toca disco; en Linux se usa `/dev/shm` (tmpfs).
- Algunos wheels precompilados de `llama-cpp-python` fallan en ciertas CPUs; puede ser necesario compilar desde fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MouseWurX/Mockingbird-Qwen2.5-0.5B-Mimic
- Articulo "The Grayman": https://huggingface.co/spaces/MouseWurX/Grayman-paper
- Modelo hermano Dither (SmolLM2-135M): https://huggingface.co/MouseWurX/Dither-SmolLM2-135M-Mimic
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- GGUF de referencia: https://huggingface.co/bartowski/Qwen2.5-0.5B-Instruct-GGUF
