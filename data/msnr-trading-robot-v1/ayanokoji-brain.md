# MSNR-Trading-Robot-V1/ayanokoji-brain

## Resumen

Ayanokoji Brain es un repositorio alojado en Hugging Face por el usuario MSNR-Trading-Robot-V1 que, pese a su nombre y a su etiqueta de modelo, no contiene un modelo de lenguaje entrenado, sino un backend de inferencia privado basado en `llama-cpp-python` y empaquetado como aplicación Docker con SDK de Gradio (puerto 7860). El autor lo describe como el "cerebro" de un proyecto llamado AYANOKOJI, orientado aparentemente a un robot de trading, y su función es servir modelos GGUF mediante una API compatible con OpenAI.

El repositorio no publica pesos propios ni una arquitectura definida: la model card indica que el backend puede cargar el archivo `Qwen2.5-3B-Instruct.Q4_K_M.gguf` (aproximadamente 1,94 GB) en hardware gratuito de CPU con 16 GB de RAM y 2 vCPU. Expone endpoints como `/v1/models`, `/v1/chat/completions`, `/api/model/status`, `/api/model/upload-chunk`, `/api/model/load` y `/api/model/unload`, lo que sugiere un sistema de gestión de modelos por carga y descarga dinámica.

Su relevancia es limitada desde el punto de vista de la investigación en IA: no hay evidencia de entrenamiento, benchmarks, licencia ni idiomas declarados, y el repositorio tiene cero descargas y cero likes en el momento de la consulta. Debe interpretarse como un contenedor de despliegue personal más que como un modelo open source evaluable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo propio; el backend ejecuta modelos GGUF de terceros mediante `llama-cpp-python` (por ejemplo, Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (depende del GGUF cargado; el ejemplo citado tiene 3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del modelo GGUF cargado) |
| Tipos de cuantizacion | GGUF; el ejemplo mencionado usa Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (gestionado mediante subida por chunks de 4 MB) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado por el autor. El repositorio empaqueta un servicio Docker con `llama-cpp-python` que actúa como servidor de inferencia para archivos GGUF cargados en tiempo de ejecución. La model card no describe datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO, porque el autor no entrena ningún modelo: únicamente despliega modelos existentes de terceros.

La innovación técnica declarada se limita a la capa de servicio: una API compatible con OpenAI (`/v1/models`, `/v1/chat/completions`), gestión de modelos por chunks de 4 MB (`/api/model/upload-chunk`), carga y descarga explícita (`/api/model/load`, `/api/model/unload`) y estado del modelo (`/api/model/status`). El despliegue está pensado para el tier gratuito de Hugging Face Spaces con `cpu-basic` (16 GB de RAM, 2 vCPU), con suspensión tras 48 horas de inactividad y reactivación en 1-3 minutos.

## Capacidades

- Servir modelos GGUF de terceros a través de una API compatible con OpenAI.
- Gestión dinámica de modelos: subida por chunks, carga, descarga y consulta de estado.
- Ejecución en CPU sin GPU, orientada al tier gratuito de Hugging Face Spaces.
- Generación de texto y chat conversacional heredados del modelo GGUF cargado (en el ejemplo, Qwen2.5-3B-Instruct).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible de forma explícita; dependería del modelo GGUF subido.
- Capacidades multilingües: no disponibles de forma declarada; dependerían del modelo GGUF subido.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Despliegue rápido de un chatbot personal en Hugging Face Spaces: el backend permite exponer un modelo GGUF pequeño (como Qwen2.5-3B-Instruct en Q4_K_M) con una API compatible con OpenAI sin necesidad de GPU, usando el tier gratuito de CPU.
- Prototipado de aplicaciones con cliente OpenAI: al exponer `/v1/chat/completions`, cualquier SDK compatible con OpenAI puede apuntar a este endpoint cambiando la URL base, lo que facilita integrar el servicio en prototipos existentes.
- Gestión remota de modelos en entornos con almacenamiento efímero: los endpoints de subida por chunks y carga/descarga permiten reemplazar el GGUF activo sin reconstruir la imagen Docker, útil en pruebas con distintos modelos pequeños.
- Backend para un bot de trading experimental (proyecto AYANOKOJI): el autor lo plantea como el componente de inferencia de su robot, donde un modelo de 3B podría generar resúmenes o respuestas a partir de datos de mercado, aunque sin garantías de calidad.
- Laboratorio de evaluación de modelos GGUF pequeños: la carga y descarga dinámica permite comparar distintos GGUF en el mismo servicio, útil para pruebas informales de cuantizaciones Q4_K_M y similares.
- Servicio de inferencia de bajo coste para demos: con suspensión tras 48 horas de inactividad y reactivación en 1-3 minutos, es adecuado para demos públicas con tráfico esporádico, no para producción con SLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en el modo declarado (ejecución en CPU); para el ejemplo Qwen2.5-3B-Instruct.Q4_K_M.gguf se requieren aproximadamente 1,94 GB de disco y espacio en RAM para el modelo y el contexto.
- Hardware declarado: `cpu-basic` de Hugging Face Spaces con 16 GB de RAM y 2 vCPU.
- GPU recomendadas: no disponible; el diseño está orientado a CPU. No se documenta soporte GPU.
- Cabe en consumer GPU: no disponible; no se especifica.
- Opciones de despliegue: Docker con SDK de Gradio (puerto 7860), `llama-cpp-python` como motor de inferencia y API compatible con OpenAI.
- Latencia y throughput estimados: no disponibles; la model card solo indica que el Space tarda 1-3 minutos en despertar tras 48 horas de inactividad.
- Almacenamiento: sin Persistent Storage (5 USD/mes opcional, no habilitado), los modelos subidos residen en disco efímero que sobrevive a las suspensiones pero se reinicia en reconstrucciones de la imagen.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con arquitectura y pesos propios, por lo que no existe una comparativa directa con modelos de la misma categoría. Como referencia del modelo de ejemplo que el autor cita cargar, Qwen2.5-3B-Instruct es un transformer denso de 3B parámetros con licencia Apache 2.0 y contexto de 32K tokens, pero esos datos pertenecen al modelo de terceros y no al repositorio Ayanokoji Brain.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, dataset, benchmarks ni licencia declarados; el repositorio es un contenedor de despliegue.
- Licencia no disponible: no se especifican términos de uso comercial del repositorio ni del código empaquetado.
- Idiomas no declarados: el soporte multilingüe depende íntegramente del GGUF que se cargue.
- Almacenamiento efímero: sin Persistent Storage, los modelos subidos se pierden al reconstruir la imagen Docker.
- Suspensión por inactividad: el servicio se duerme tras 48 horas sin tráfico y tarda 1-3 minutos en reactivarse, lo que lo hace inadecuado para cargas sensibles a latencia.
- Riesgo de alucinación: heredado del modelo GGUF cargado; no hay controles adicionales documentados.
- Sesgos conocidos: no disponibles; dependerían del modelo subido.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, sin evidencia de uso o mantenimiento.
- Nombre y encuadre engañosos: la etiqueta de "modelo" y el nombre "ayanokoji-brain" pueden llevar a confusión sobre la naturaleza real del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MSNR-Trading-Robot-V1/ayanokoji-brain
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
