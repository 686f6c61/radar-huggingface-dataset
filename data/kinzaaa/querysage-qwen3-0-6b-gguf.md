# Kinzaaa/QuerySage-Qwen3-0.6B-GGUF

## Resumen

QuerySage es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B de Alibaba Qwen, especializado en la depuración de consultas MySQL 8. Lo desarrolla el usuario Kinzaaa (kinza7124) en el contexto del Qwen Local Hackathon 2026 (Qwen Pakistan). El modelo recibe un esquema de base de datos, una consulta SQL y, opcionalmente, el error devuelto por MySQL, y responde con un objeto JSON que identifica el tipo de error, la causa, la consulta corregida con el cambio mínimo y una explicación.

La relevancia del modelo reside en su enfoque de validación por ejecución: cada predicción se ejecuta en MySQL 8 y solo se considera correcta si devuelve las mismas filas que la consulta de referencia. Sobre 735 consultas de prueba de dominios y esquemas no vistos, la precisión de corrección pasa del 34,1 % del Qwen3-0.6B base al 90,3 % con QuerySage. Además, el modelo está pensado para ejecutarse en CPU de portátil (unos 4 segundos por diagnóstico con la cuantización Q8_0), sin GPU ni servicios en la nube.

Arquitectura transformer densa de 596 millones de parámetros, con una longitud de contexto operativa de 4096 tokens en los ejemplos de uso. Se distribuye únicamente en formato GGUF para llama.cpp, con dos cuantizaciones: Q8_0 (639 MB) y Q4_K_M (397 MB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), ajuste fino mediante LoRA sobre el modelo base |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en los ejemplos de uso (n_ctx=4096); contexto nativo del Qwen3-0.6B no especificado en la informacion disponible |
| Tipos de cuantizacion | Q8_0 (639 MB) y Q4_K_M (397 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el adaptador LoRA se entrena sobre safetensors del modelo base |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros, y se ajusta mediante LoRA con rango 16 y alpha 32 aplicado a todas las proyecciones de atencion y MLP, usando la libreria Unsloth. El entrenamiento consistio en 2 epocas con learning rate 2e-4, decaimiento coseno, batch efectivo de 16, precision fp16 y calculo de la perdida solo sobre las respuestas. Se ejecuto en una Tesla T4 gratuita de Google Colab en 36 minutos, con un pico de 3,2 GB de VRAM.

El conjunto de datos contiene 7.940 ejemplos verificados por ejecucion que cubren 23 tipos de error de MySQL mas una clase sin error. Las consultas provienen de los datasets gretelai/synthetic_text_to_sql y b-mc2/sql-create-context; cada consulta rota se ejecuto en MySQL 8 y solo se conservo si generaba el codigo de error esperado. La separacion de test es estricta: Gretel se divide por dominio y Spider/WikiSQL por esquema, de modo que el conjunto de evaluacion no comparte dominios ni esquemas con el entrenamiento. El dataset tiene licencia CC-BY-SA-4.0. El modelo espera el chat template de Qwen con el bloque think vacio (etiquetas think desactivadas) y responde en JSON con las claves `error_type`, `cause`, `fixed_query` y `explanation`.

## Capacidades

- Generacion de texto especializada en depuracion de SQL para MySQL 8.
- Diagnostico de errores: clasifica el tipo de error entre 23 categorias de MySQL mas la clase `no_error`.
- Correccion de consultas aplicando el cambio minimo necesario y devolviendo la consulta corregida.
- Explicacion en lenguaje natural de la causa del error y del arreglo aplicado.
- Salida estructurada en JSON con cuatro claves fijas; el 100 % de las predicciones del conjunto de test fueron JSON valido.
- Acepta como entrada el esquema de la base de datos, la consulta y, opcionalmente, el mensaje de error de MySQL.
- Deteccion de consultas ya correctas (clase `no_error`), aunque con falsos positivos de error en el 13,6 % de los casos.
- Capacidades multilingues: solo ingles.
- Soporte de tool calling, agentes, vision o audio: no disponible (no se menciona en la informacion proporcionada).

## Casos de uso

- Asistente de depuracion en el IDE o en el navegador: el modelo puede integrarse en un editor o en una pagina web (el autor ofrece una demo con llama.cpp compilado a WebAssembly) para diagnosticar consultas SQL sin enviar datos a un servidor, gracias a que se ejecuta en CPU local.
- Revision en pipelines de CI/CD: ejecutar el modelo sobre las consultas de las migraciones o del codigo de la aplicacion antes del despliegue, usando la salida JSON para bloquear cambios que introduzcan errores de sintaxis o de agrupacion.
- Formacion y soporte a desarrolladores: explicar por que falla una consulta y proponer el arreglo minimo resulta adecuado para entornos de aprendizaje o para equipos con poca experiencia en MySQL 8.
- Preprocesado de errores en produccion: dado un error 1111, 1055 u otro capturado en logs, el modelo genera una causa y una correccion candidata que un ingeniero puede revisar; su latencia de unos 3-4 segundos en portatil lo hace viable para triaje asincrono.
- Herramienta de escritorio o CLI offline: con la cuantizacion Q4_K_M (397 MB) cabe en un portatil modesto y funciona sin conexion, util en entornos con restricciones de red o de confidencialidad de datos.
- Generacion de tests de regresion SQL: la consulta corregida y la explicacion pueden alimentar la creacion de casos de prueba que reproduzcan el error y verifiquen el arreglo en una transaccion revertida, como hace la aplicacion del autor.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B | QuerySage |
|---|---:|---:|
| Precision de correccion, 735 consultas de test de dominios y esquemas no vistos | 34,1 % | 90,3 % |
| Precision de correccion, 55 bugs escritos a mano sobre la base Sakila de MySQL | 36,4 % | 87,3 % |
| Tipo de error correcto, test | 13,6 % | 91,6 % |
| JSON valido, test | 97,4 % | 100 % |

Rendimiento local sobre los 55 bugs reales (CPU Intel Core de 11 generacion, llama.cpp, sin GPU): Q8_0 tiene una mediana de 4,4 s por diagnostico y 90,9 % de precision en el tipo de error; Q4_K_M tiene una mediana de 3,1 s y 85,5 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el modelo ocupa el tamano del archivo GGUF (639 MB para Q8_0, 397 MB para Q4_K_M) mas el overhead de llama.cpp.
- GPU recomendadas: no disponible; el autor no documenta requisitos de GPU. El entrenamiento se hizo en una Tesla T4 con 3,2 GB de pico de VRAM.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM, aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (llama-cpp-python), Ollama (el repositorio incluye un `Modelfile`), aplicacion FastAPI + React del autor y compilacion a WebAssembly para navegador.
- Latencia y throughput: mediana de 4,4 s por diagnostico con Q8_0 y 3,1 s con Q4_K_M en un portatil Intel Core de 11 generacion; throughput no documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| QuerySage-Qwen3-0.6B | 0,596 B | 4096 (uso) | Depuracion MySQL 8 con salida JSON | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-0.6B (base) | 0,596 B | no disponible en la informacion | Generacion de texto general | Apache 2.0 | Safetensors y GGUF |
| Modelos SQL generalistas de mayor tamano | no disponible | no disponible | Text-to-SQL y depuracion | no disponible | no disponible |

La comparacion directa con el modelo base es la unica documentada: QuerySage mejora la precision de correccion del 34,1 % al 90,3 % y la clasificacion del tipo de error del 13,6 % al 91,6 % en el conjunto de test. No se dispone de datos de benchmarks frente a otros modelos especializados en SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Sobre consultas que ya son correctas, el modelo reporta un error falso el 13,6 % de las veces; conviene validar la clase `no_error` antes de aplicar cambios automaticos.
- Es mas debil en desajustes de numero de columnas y valores en INSERT (43 % de acierto) y en errores de ONLY_FULL_GROUP_BY (67 %).
- Solo soporta ingles; no se documenta soporte de otros idiomas.
- Especifico de MySQL 8: no se ha validado en otras versiones de MySQL ni en otros motores SQL (PostgreSQL, SQLite, etc.).
- La licencia del modelo es Apache 2.0, pero el dataset de entrenamiento es CC-BY-SA-4.0, lo que puede imponer obligaciones de atribucion y comparticion si se redistribuye el modelo o se derivan datos.
- Riesgo de alucinacion en la explicacion de la causa y en la consulta corregida; el autor mitiga esto ejecutando cada prediccion en MySQL 8 durante la evaluacion, practica recomendable en produccion.
- El contexto operativo documentado es de 4096 tokens; esquemas muy grandes pueden truncarse.
- Modelo de 0,6 mil millones de parametros: su capacidad para consultas muy complejas o esquemas extensos es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Kinzaaa/QuerySage-Qwen3-0.6B-GGUF
- Demo en navegador: https://querysage-nu.vercel.app
- Repositorio (codigo, app, dataset y notebook de entrenamiento): https://github.com/kinza7124/querysage
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset b-mc2/sql-create-context: https://huggingface.co/datasets/b-mc2/sql-create-context
