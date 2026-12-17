# atharvanagane/ask-sql-lora

## Resumen

AskSql es un adaptador LoRA (QLoRA) de generacion de SQL a partir de lenguaje natural, desarrollado por atharvanagane y publicado en Hugging Face. Se entrena sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct mediante PEFT, con rango 16, alpha 32, 2 epocas y semilla 42, utilizando 7.345 ejemplos del dataset Spider (xlangai/spider). El objetivo es mejorar la precision de ejecucion en tareas text-to-SQL respecto al modelo base sin necesidad de reentrenar los pesos completos.

El adaptador es relevante para desarrolladores que quieren un componente ligero (0,1 GB de repositorio) para traducir preguntas en lenguaje natural a consultas SQL sobre esquemas de bases de datos, desplegable sobre un modelo de 1.5B parametros que cabe en GPU de consumo. La evaluacion publicada en el conjunto de desarrollo de Spider (1.034 preguntas, cuantizacion 4-bit, decodificacion greedy) reporta una precision de ejecucion del 71,08 % con el adaptador y 3 filas de ejemplo, frente al 64,12 % del modelo base con las mismas filas y el 59,57 % del modelo base solo con el esquema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r=16, alpha=32) sobre transformer Qwen2.5-Coder-1.5B-Instruct |
| Parametros totales | No disponible (adaptador; el modelo base tiene 1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (usado en la evaluacion publicada); otras no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=16, alpha=32) entrenado con QLoRA sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros especializado en codigo. El entrenamiento se realizo durante 2 epocas con semilla 42 sobre 7.345 ejemplos del dataset Spider (xlangai/spider), un corpus estandar de text-to-SQL con esquemas de bases de datos SQLite y preguntas en lenguaje natural.

No se documentan en la informacion disponible detalles sobre la composicion exacta del dataset, el uso de RLHF/DPO, la longitud de contexto durante el entrenamiento ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El adaptador se distribuye como pesos PEFT en safetensors y requiere cargar el modelo base para su uso.

## Capacidades

- Generacion de consultas SQL a partir de preguntas en lenguaje natural y un esquema de base de datos.
- Razonamiento sobre esquemas: el adaptador mejora el uso de filas de ejemplo del esquema (3 filas de ejemplo elevan la precision del 64,12 % al 71,08 %).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el dataset Spider es predominantemente en ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el adaptador traduce preguntas de analistas a SQL sobre esquemas SQLite, aprovechando las filas de ejemplo para desambiguar columnas y valores; es adecuado por su tamano reducido y su mejora medida frente al modelo base.
- Generacion de SQL en herramientas de BI: integrado en un panel que recibe la pregunta del usuario y el esquema de la tabla, el modelo produce la consulta que luego se ejecuta en modo solo lectura.
- Educacion y formacion en SQL: el modelo puede mostrar consultas generadas a partir de enunciados en lenguaje natural para que estudiantes las revisen y comparen con su propia solucion.
- Prototipado rapido de pipelines de datos: para equipos que necesitan convertir especificaciones en lenguaje natural en consultas de extraccion sobre bases de datos de prueba, el adaptador ofrece una linea base ligera que cabe en GPU de consumo.
- Automatizacion de informes ad hoc: en un flujo donde el usuario describe una metrica y el sistema genera la consulta, el modelo sirve como primer paso antes de validacion humana.
- Evaluacion comparativa de text-to-SQL: el adaptador y su script de evaluacion simplificado permiten reproducir experimentos de precision de ejecucion sobre Spider dev con un modelo de 1.5B.

## Benchmarks y rendimiento

Resultados publicados en Spider dev (1.034 preguntas, cuantizacion 4-bit, decodificacion greedy):

| Configuracion | Precision de ejecucion |
|---|---|
| Modelo base, solo esquema | 59,57 |
| Modelo base + 3 filas de ejemplo | 64,12 |
| Adaptador AskSql + 3 filas de ejemplo | 71,08 |

Nota del autor: la puntuacion se obtuvo con un script simplificado de precision de ejecucion, no con el evaluador oficial de Spider.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1.5B en 4-bit ocupa del orden de 1-2 GB, y el adaptador anade 0,1 GB de repositorio.
- GPU recomendadas: no disponibles; por tamano, el modelo base cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Cabe en GPU de consumo: si, al tratarse de un modelo base de 1.5B con adaptador LoRA.
- Opciones de despliegue: no documentadas en la informacion disponible; al ser PEFT sobre Qwen2.5-Coder, es compatible con bibliotecas que cargan adaptadores PEFT, aunque no se confirman vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se apoya en Qwen/Qwen2.5-Coder-1.5B-Instruct (1.5B parametros, licencia Apache 2.0), pero no se han publicado comparativas frente a otros adaptadores text-to-SQL.

## Limitaciones y advertencias

- La precision de ejecucion se midio con un script simplificado, no con el evaluador oficial de Spider; los numeros no son directamente comparables con la literatura.
- Entrenamiento con una sola semilla (42) y solo sobre SQLite; no se evalua generalizacion a otros motores SQL.
- El SQL generado puede ser incorrecto; el autor recomienda ejecutarlo en modo solo lectura.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; el autor advierte explicitamente de que las consultas pueden ser erroneas.
- Limitaciones de contexto o idioma: no disponibles; el dataset Spider es principalmente en ingles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, sujeta a las condiciones del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Caveat para produccion: al ser un adaptador LoRA, requiere cargar el modelo base; no se documentan requisitos de despliegue ni pruebas fuera de Spider dev.

## Enlaces

- Hugging Face: https://huggingface.co/atharvanagane/ask-sql-lora
- Codigo: https://github.com/atharva-nagane/AskSql
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/xlangai/spider
