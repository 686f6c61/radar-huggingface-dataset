# isbondarev/phi-3-mini-4k-instruct-adapter-sql

## Resumen

`isbondarev/phi-3-mini-4k-instruct-adapter-sql` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `microsoft/Phi-3-mini-4k-instruct`, un transformer decoder-only de 3.800 millones de parametros con ventana de contexto de 4.096 tokens. El adaptador ha sido publicado por el usuario isbondarev y, por su nombre y el dataset de entrenamiento (`user_dataset`), esta orientado a tareas de generacion de SQL, aunque la model card no documenta explicitamente el contenido ni la composicion de los datos.

El repositorio es de pequeno tamano (0,1 GB), coherente con un adaptador LoRA que solo almacena los pesos de las matrices de baja dimension y no el modelo completo. Se distribuye en formato safetensors y es compatible con la libreria `peft` y con el ecosistema de Llama Factory, la herramienta que se uso presumiblemente para el entrenamiento.

Su relevancia es limitada: se trata de un experimento de ajuste fino con muy poca traccion (13 descargas, 0 likes) y sin documentacion tecnica sustantiva. Resulta util unicamente como referencia de como aplicar LoRA sobre Phi-3-mini para tareas de generacion de consultas SQL, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Phi-3-mini) |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 3.800 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada del modelo base Phi-3-mini-4k) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el base admite cuantizacion GGUF/AWQ por separado) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la licencia de Phi-3-mini, MIT con terminos adicionales) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre `microsoft/Phi-3-mini-4k-instruct`. Phi-3-mini es un transformer decoder-only denso de 3.800 millones de parametros, entrenado por Microsoft con un enfoque en datos de alta calidad tipo "libro de texto" y con soporte nativo de contexto de 4.096 tokens. El adaptador modifica un subconjunto de las matrices de atencion y proyeccion del modelo base mediante descomposicion de bajo rango, sin alterar el resto de pesos.

Los hiperparametros declarados en la model card son: learning rate 1e-4, batch de entrenamiento 4, batch de evaluacion 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con warmup del 10 %, y una sola epoca. El entrenamiento se realizo con PEFT 0.18.1, Transformers 4.57.1, PyTorch 2.11.0+cu126, Datasets 4.0.0 y Tokenizers 0.22.2. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos y datos de entrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Phi-3-mini-4k-instruct.
- Generacion de consultas SQL: es el proposito inferido del nombre del adaptador y del dataset `user_dataset`; no hay evaluacion publicada que lo confirme.
- Razonamiento basico y matematicas elementales, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado en el adaptador; el modelo base no lo declara de forma nativa.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles (Phi-3-mini es solo texto).

## Casos de uso

- Prototipado de generacion de SQL: usar el adaptador junto con Phi-3-mini para traducir preguntas en lenguaje natural a consultas SQL en entornos de prueba, aprovechando el ajuste fino sobre un dataset presumiblemente de pares pregunta-SQL.
- Asistente interno de bases de datos: integrar el modelo en una herramienta de linea de comandos o notebook para que analistas escriban consultas sin conocer el esquema, con validacion humana posterior.
- Generacion de consultas en pipelines de ETL: emplear el adaptador para producir borradores de consultas que luego se revisan y ejecutan en un entorno controlado, nunca de forma autonoma.
- Educacion y formacion: usar el modelo como ejemplo didactico de como aplicar LoRA con Llama Factory sobre un modelo pequeno para una tarea vertical concreta.
- Investigacion sobre ajuste fino eficiente: servir como punto de partida para reproducir el entrenamiento y comparar hiperparametros o tamanos de rango LoRA.
- Generacion de consultas para pruebas automatizadas: crear consultas SQL de ejemplo para poblar fixtures de test en proyectos de desarrollo, siempre con revision manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada `lora_adapter` con la lista de resultados vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base Phi-3-mini en fp16 requiere aproximadamente 7,6 GB de VRAM, y en cuantizacion de 4 bits en torno a 2,5-3 GB.
- GPU recomendadas: A100 o H100 para despliegue en fp16 con mayor throughput; RTX 4090, RTX 3090 o RTX 4080 para uso en fp16 o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB de VRAM en fp16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 3070) o con 4-6 GB en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el modelo base fusionado con el adaptador; transformers + peft para cargar el adaptador directamente. La fusion del adaptador con el base es recomendable antes de servir en produccion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isbondarev/phi-3-mini-4k-instruct-adapter-sql | Adaptador LoRA sobre 3.800 M | 4.096 | Ajuste fino para SQL | other | Hugging Face, 13 descargas |
| microsoft/Phi-3-mini-4k-instruct | 3.800 M | 4.096 | Modelo base instructivo general | MIT con terminos | Hugging Face, ampliamente usado |
| Adaptadores SQL sobre Llama 3 8B (varios autores) | Adaptador sobre 8.000 M | 8.192 | Ajuste fino para SQL | variable | Hugging Face |
| CodeLlama-7B-Instruct | 6.700 M | 16.384 | Codigo y SQL | Llama 2 custom | Hugging Face, Meta |

La comparativa es orientativa: no hay datos de rendimiento publicados para el adaptador, por lo que no puede establecerse una jerarquia de calidad frente a las alternativas.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe el dataset, el dominio SQL cubierto ni los idiomas, lo que impide evaluar su calidad de forma objetiva.
- Riesgo alto de alucinacion en la generacion de SQL: sin evaluacion publicada, las consultas generadas pueden ser sintacticamente validas pero semanticamente incorrectas; requiere validacion humana y tests en el esquema real.
- Sesgos: no documentados; hereda los sesgos del modelo base y los del dataset de ajuste, que se desconoce.
- Limitacion de contexto: 4.096 tokens, insuficiente para esquemas de base de datos grandes o conversaciones largas sin truncado o resumen previo.
- Idiomas: no disponibles; el ajuste fino puede haber degradado el multilingueismo del modelo base si el dataset era solo en ingles.
- Licencia "other": hereda los terminos de Phi-3-mini; conviene revisar las condiciones de uso comercial de Microsoft antes de desplegarlo en produccion.
- Madurez: 13 descargas y 0 likes indican un experimento personal sin validacion de la comunidad; no se recomienda su uso en produccion sin una evaluacion propia.
- Una sola epoca de entrenamiento y sin datos de evaluacion: el adaptador puede estar infraajustado o sobreajustado al dataset, sin forma de saberlo a partir de la informacion publicada.

## Enlaces

- Hugging Face: https://huggingface.co/isbondarev/phi-3-mini-4k-instruct-adapter-sql
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Llama Factory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- PEFT (libreria): https://github.com/huggingface/peft
