# ggufvault/LightOnOCR-3-4B-GGUF

## Resumen
LightOnOCR-3-4B-GGUF es la version cuantizada en formato GGUF del modelo LightOnOCR-3-4B de LightOn (lightonai), un modelo multimodal de vision-lenguaje especializado en OCR, comprension de documentos, grounding visual y analisis de tablas y formularios. Esta publicacion concreta la realiza el usuario ggufvault y generada con llama.cpp, con el objetivo de permitir despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo parte de una arquitectura Qwen3_5ForConditionalGeneration con 4.205.751.296 parametros de peso (la model card del cuantizador indica 4,54B de parametros) y se distribuye bajo licencia Apache 2.0. Su pipeline es image-text-to-text y el repositorio ocupa 10,1 GB.

Es relevante ahora porque Ofrece una alternativa autocontenida y ejecutable en hardware de consumo para tareas de extraccion de texto, analisis de layouts y comprension documental, que en modelos equivalentes suelen requerir despliegues en servidor o APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; la model card indica 4,54B |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (edicion estatica); IQ4_NL, IQ4_XS, IQ3_M disponibles en el repositorio i1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con archivo mmproj para la parte de vision; el modelo base usa safetensors en transformers |

## Arquitectura y entrenamiento
El modelo base LightOnOCR-3-4B emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. En el repositorio GGUF los pesos se distribuyen mediante llama.cpp con un archivo mmproj separado que contiene el proyector multimodal y los pesos de vision. La plantilla de chat embebida es ChatML con un total de 7.759 caracteres y es compatible con `--jinja`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

El proceso de cuantizacion ha usado una mezcla de calibracion denominada vlm_multimodal (VLM Vision / OCR / GUI Calibration Mix) que combina VLM OCR/GUI/Chart Probes con Bartowski v5 y teknium/OpenHermes-2.5, orientada a prompts de layout de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto y comprension multimodal imagen-texto.
- OCR y extraccion de texto de imagenes y documentos.
- Comprension de documentos y analisis de layouts.
- Reconocimiento de tablas y formularios.
- Grounding visual con coordenadas.
- Analisis de graficos y diagramas.
- Soporte de tool calling / function calling segun la plantilla de chat ChatML proporcionada.
- Plantilla con "etiquetas think" para modo de razonamiento.
- Soporte conversacional multi-turno.

## Casos de uso
- Digitalizacion masiva de documentos escaneados: el modelo puede procesar facturas, contratos y expedientes y devolver texto estructurado con visual grounding, lo que permite integraciones locales sin enviar datos a APIs externas.
- Extraccion de datos de formularios: al reconocer la estructura del formulario y devolver pares campo-valor con coordenadas, se puede automatizar la entrada de datos en sistemas de gestion documental.
- Lectura y extraccion de tablas: util para convertir tablas impresas o en PDF a estructuras tabulares reutilizables, gracias a su soporte especifico de tablas y grounding.
- Analisis de graficos e informes: el modelo puede interpretar graficos e informes financieros o tecnicos para generar resumenes o responder preguntas sobre los datos representados.
- Asistente de accesibilidad: el modelo puede describir imagenes, leer documentos en voz alta o interpretar contenido visual para personas con discapacidad visual en una aplicacion local.
- Automatizacion de flujos con tool calling: integrar el modelo en agentes que, tras extraer informacion de una imagen, llamen a funciones para registrar resultados en un CRM o ERP.
- Procesamiento en entornos con requisitos de privacidad: al ejecutarse en local con GGUF y llama.cpp, el modelo es adecuado para documentos sensibles que no deben salir de la organizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: partiendo de los 4,2-4,5B parametros, el consumo aproximado es de 4-5 GB en Q4_K_M, 5-6 GB en Q5_K_M y 6-7 GB en Q6_K, ademas del archivo mmproj y del cache de contexto.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090 o RTX 3090 para uso individual con buena latencia; RTX 3060 de 12 GB o RTX 4070 en configuraciones Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superior con cuantizacion Q4_K_M; en 6 GB puede requerir cuidado con el contexto y el mmproj.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio no referencia vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/LightOnOCR-3-4B-GGUF | 4,2-4,5B | No disponible | No disponible | Apache 2.0 | GGUF, repositorio con Q6_K/Q5_K_M/Q4_K_M |
| lightonai/LightOnOCR-3-4B | 4,2-4,5B | No disponible | No disponible | Apache 2.0 | Modelo base en transformers y safetensors |
| ggufvault/LightOnOCR-3-4B-i1-GGUF | 4,2-4,5B | No disponible | No disponible | Apache 2.0 | Variante iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) |

No se dispone de informacion sobre otros modelos comparables de vision-OCR en la informacion proporcionada.

## Limitaciones y advertencias
- Al ser una cuantizacion, Q4_K_M y Q5_K_M pueden degradar la precision en grounding de coordenadas y OCR de imagenes de baja resolucion en comparacion con el modelo base.
- La model card no detalla sesgos conocidos ni riesgos de alucinacion especificos; como modelo OCR multimodal, puede inventar texto o campos en imagenes borrosas o mal iluminadas.
- No se dispone de informacion sobre los idiomas soportados; el rendimiento en castellano o idiomas distintos del ingles no esta documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben cumplir las condiciones de atribucion y aviso de cambios.
- No se han publicado benchmarks ni evaluaciones independientes para esta cuantizacion.
- El archivo mmproj debe descargarse y configurarse correctamente en llama.cpp u Ollama; una configuracion incorrecta provoca fallos en el procesamiento de imagenes.
- El repositorio es de reciente creacion (29 de diciembre de 2026) y no muestra descargas ni likes en el momento de la consulta.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/LightOnOCR-3-4B-GGUF
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-4B
- Variante i1-GGUF: https://huggingface.co/ggufvault/LightOnOCR-3-4B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
