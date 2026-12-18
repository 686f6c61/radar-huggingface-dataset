# kkagewind/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`kkagewind/kanana-1.5-8b-instruct-2505-Safe-DPO` es un modelo de generacion de texto de 8.030.285.824 parametros (aproximadamente 8,03 mil millones) publicado en Hugging Face por el usuario `kkagewind`. Se trata de un ajuste fino (finetune) de tipo instructivo etiquetado como "Safe-DPO", lo que sugiere un entrenamiento posterior con DPO (Direct Preference Optimization) orientado a la seguridad, aunque la model card no aporta detalles sobre el procedimiento. El nombre del repositorio remite a la familia Kanana 1.5 de 8B en su variante instruct de mayo de 2025, pero no se confirma en la informacion disponible la relacion exacta con el modelo original.

El modelo se distribuye en formato safetensors bajo arquitectura tipo Llama (tag `llama`), con licencia Apache 2.0 y soporte declarado unicamente para ingles. El repositorio ocupa 16,1 GB, coherente con pesos en precision de 16 bits para un modelo de 8B. Es relevante por su licencia permisiva y su compatibilidad con el ecosistema transformers y text-generation-inference, aunque su adopcion publica es practicamente nula (0 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`); detalles de capas, cabezas y dimension oculta no disponibles |
| Parametros totales | 8.030.285.824 (aproximadamente 8,03B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles de forma explicita; el repositorio contiene pesos safetensors en precision completa (16,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue una arquitectura tipo Llama (tag `llama`) con 8,03B de parametros, gestionada mediante la libreria `transformers`. No se detallan el numero de capas, la dimension del modelo, el tipo de atencion (estandar o con variantes como GQA) ni la ventana de contexto maxima.

Respecto al entrenamiento, la model card indica unicamente que se trata de un "Uploaded finetuned model" desarrollado por `kkagewind`, afinado con Unsloth y la libreria TRL de Hugging Face, con una velocidad de entrenamiento declarada de 2x respecto a un entrenamiento convencional. El sufijo "Safe-DPO" del nombre sugiere una fase de alineacion con DPO enfocada en seguridad, pero no se especifican el dataset, el numero de tokens de entrenamiento, la composicion de los datos, ni si existio una fase previa de RLHF o SFT. El campo `base_model` del Hub apunta al propio repositorio (`kkagewind/kanana-1.5-8b-instruct-2505-Safe-DPO`), lo que deja sin aclarar cual es el modelo progenitor real en la cadena de finetuning.

## Capacidades

- Generacion de texto conversacional en ingles, segun los tags `text-generation` y `conversational`.
- Ajuste instructivo y presunto alineamiento de seguridad derivado del sufijo "Safe-DPO" (no documentado).
- Compatibilidad con `transformers`, `text-generation-inference` y `endpoints_compatible`, lo que permite despliegue en infraestructura estandar del Hub.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision, audio, modo thinking ni etiquetas think.
- Capacidades multilingues no documentadas; el unico idioma declarado es ingles.

## Casos de uso

- Chatbot conversacional en ingles: el modelo puede servir como base para asistentes de texto en aplicaciones donde se requiera una licencia Apache 2.0 sin restricciones comerciales, desplegado via transformers o TGI.
- Prototipado rapido de aplicaciones de generacion de texto: su tamano de 8B y formato safetensors facilitan la carga en entornos de desarrollo con GPUs de gama alta para pruebas de concepto.
- Experimentacion academica con tecnicas de alineacion: al declararse afinado con Unsloth y TRL, puede utilizarse como ejemplo reproducible de finetuning con DPO en modelos de 8B.
- Evaluacion comparativa de modelos de seguridad: si el sufijo "Safe-DPO" refleja un entrenamiento orientado a reducir respuestas daninas, puede incorporarse a estudios sobre comportamiento seguro en modelos open source, siempre que se valide empiricamente.
- Base para nuevos finetunes: su licencia permisiva y su naturaleza instructiva permiten reutilizarlo como punto de partida para ajustes especificos en dominios concretos en ingles.
- Despliegue en pipelines de text-generation-inference: la compatibilidad declarada con TGI y endpoints del Hub permite integrarlo en servicios de inferencia gestionados sin conversion adicional de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 8-9 GB de pesos; con cuantizacion a 4 bits: aproximadamente 4-5 GB de pesos.
- GPU recomendadas para precision completa: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para contextos cortos.
- Compatibilidad con GPU de consumo: si cabe en RTX 4090 (24 GB) en FP16 con contexto limitado, y en GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti) usando cuantizacion 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), y en principio llama.cpp, Ollama o vLLM tras conversion a los formatos correspondientes (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| kkagewind/kanana-1.5-8b-instruct-2505-Safe-DPO | 8,03B | No disponible | Apache 2.0 | Ingles | Hugging Face (0 descargas) |
| Llama 3.1 8B Instruct (Meta) | 8,03B | 128K tokens | Llama 3.1 Community License | Multilingue | Hugging Face, ampliamente adoptado |
| Mistral 7B Instruct (Mistral AI) | 7,24B | 32K tokens | Apache 2.0 | Ingles y otros | Hugging Face, ampliamente adoptado |
| Qwen2.5 7B Instruct (Alibaba) | 7,62B | 128K tokens | Apache 2.0 | Multilingue | Hugging Face, ampliamente adoptado |

La comparativa se ofrece como referencia de categoria (modelos instructivos de 7-8B con licencia permisiva). Los datos de los modelos alternativos provienen de conocimiento general y no de la informacion proporcionada en esta consulta; deben verificarse en sus respectivas model cards. No hay benchmarks publicados de este finetune que permitan comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un finetune de un modelo base de 8B en ingles, es previsible que herede sesgos del corpus original, pero no hay evidencia publicada en la informacion disponible.
- Riesgo de alucinacion: no evaluado; no existen benchmarks ni evaluaciones de fidelidad publicadas.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles y no se especifica la longitud de contexto, lo que impide garantizar conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificaciones con atribucion; no obstante, el origen real de los pesos (posible derivacion de Kanana 1.5, con licencia propia) no esta aclarado, por lo que conviene verificar la cadena de licencias antes de un uso comercial.
- Advertencia de procedencia: el campo `base_model` apunta al propio repositorio, lo que sugiere un posible error de configuracion; la model card es generica (plantilla de Unsloth) y no documenta datos de entrenamiento, evaluacion ni seguridad efectiva.
- Adopcion practicamente nula (0 descargas, 0 likes) y ausencia de benchmarks: no se recomienda su uso en produccion sin una evaluacion propia previa.
- La etiqueta "Safe-DPO" no garantiza comportamiento seguro; no hay evaluaciones de red teaming ni de tasas de rechazo documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/kkagewind/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio citado en la model card): https://github.com/unslothai/unsloth
