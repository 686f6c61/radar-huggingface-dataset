# alezz12/FineTune-CodeLLaMA-Debugger

## Resumen

FineTune-CodeLLaMA-Debugger es un repositorio de Hugging Face publicado por el desarrollador alezz12 (Alezz Aldumaini) cuyo objetivo es el ajuste fino de CodeLlama-7b-Instruct para la correccion automatica de errores en codigo Python. El autor lo presenta como la primera version de un proyecto de investigacion sobre bug fixing con QLoRA, cuyo desarrollo continuo se ha trasladado a GitHub.

El repositorio no contiene pesos del modelo: es un espacio de referencia para los scripts de entrenamiento de la primera iteracion. El propio autor reporta un resultado negativo: sobre 20 correcciones de errores no vistas durante el entrenamiento, el ajuste fino con 60 ejemplos no mejoro al modelo base, y el modelo ajustado devolvio el codigo defectuoso sin cambios en 13 de 20 casos frente a 7 de 20 del modelo original.

Su relevancia es metodologica mas que practica: documenta un caso de estudio sobre cuando el ajuste fino con pocos ejemplos no aporta mejoras en tareas de depuracion de codigo, lo que resulta util para investigadores que disenan experimentos de QLoRA sobre modelos de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de CodeLlama-7b-Instruct) |
| Parametros totales | 7 mil millones (modelo base CodeLlama-7b-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA (cuantizacion de 4 bits durante el ajuste fino); no se especifican formatos de inferencia |
| Idiomas soportados | Codigo (Python); el campo de idioma del repositorio es "code" |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio no contiene pesos del modelo |

## Arquitectura y entrenamiento

El modelo parte de CodeLlama-7b-Instruct de Meta, un transformer decoder-only de 7 mil millones de parametros especializado en codigo. El ajuste fino se realizo con QLoRA, una tecnica de adaptacion de bajo rango con cuantizacion de 4 bits que reduce los requisitos de memoria de GPU durante el entrenamiento.

Segun la model card, el experimento utilizo 60 ejemplos de correccion de errores en Python. No se detallan la composicion del dataset, el numero de tokens de entrenamiento, la configuracion de hiperparametros ni la existencia de etapas de RLHF o DPO. El autor indica que la evaluacion se realizo sobre 20 casos no vistos y que los scripts publicados corresponden a la primera version del proyecto, mantenidos solo como referencia.

## Capacidades

- Generacion y edicion de codigo Python en el contexto de tareas de depuracion.
- Ajuste fino con QLoRA documentado mediante scripts reproducibles.
- Evaluacion comparativa entre modelo base y modelo ajustado sobre un conjunto de 20 casos de bug fixing.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- No se documentan capacidades multilingues mas alla del codigo Python.

## Casos de uso

- Reproduccion de experimentos de QLoRA sobre modelos de codigo: los scripts permiten replicar el ajuste fino de CodeLlama-7b-Instruct con pocos ejemplos para estudiar el efecto del fine-tuning en tareas de depuracion.
- Investigacion sobre sobreajuste con datasets pequenos: el resultado negativo documentado (13 de 20 devoluciones sin cambios frente a 7 de 20 del base) sirve como referencia para disenar controles en experimentos de ajuste fino.
- Diseno de evaluaciones de bug fixing: el protocolo de 20 casos no vistos y la metrica de devolucion sin cambios pueden reutilizarse como plantilla de evaluacion.
- Formacion y divulgacion tecnica: el caso ilustra por que el ajuste fino con 60 ejemplos no garantiza mejoras en generacion de codigo.
- Base para pipelines de correccion automatica de codigo: el modelo base CodeLlama-7b-Instruct puede emplearse como punto de partida antes de aplicar tecnicas de ajuste fino mas robustas.
- Analisis de fallos en generacion de codigo: comparar las salidas del modelo base y del ajustado permite clasificar modos de fallo (no modificar el codigo, introducir cambios incorrectos, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente una metrica propia sobre 20 casos de bug fixing no vistos:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Correcciones exactas | 0 de 20 | 0 de 20 |
| Devoluciones del codigo defectuoso sin cambios | 7 de 20 | 13 de 20 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo denso de 7 mil millones de parametros en precision completa se situaria en torno a 28 GB, y en cuantizacion de 4 bits alrededor de 4 a 5 GB, aunque estos valores son estimaciones generales y no figuran en la ficha del modelo.
- GPU recomendadas: no especificadas por el autor. El empleo de QLoRA sugiere ejecucion viable en GPU con al menos 16 GB de VRAM para el entrenamiento.
- Cabe en GPU de consumo: no confirmado en la informacion disponible.
- Opciones de despliegue: no documentadas; el repositorio no incluye pesos ni configuraciones de servidores de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en bug fixing | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| FineTune-CodeLLaMA-Debugger | 7B (base) | No disponible | 0 de 20 correcciones exactas | MIT | No (solo scripts) |
| CodeLlama-7b-Instruct | 7B | No disponible | 0 de 20 en el conjunto del autor | Licencia de CodeLlama | Si, en Hugging Face |
| CodeLlama-13b-Instruct | 13B | No disponible | No disponible | Licencia de CodeLlama | Si, en Hugging Face |
| StarCoder2-7B | 7B | No disponible | No disponible | Licencia BigCode | Si, en Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado evaluaciones comparables de bug fixing en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no publica pesos del modelo: solo contiene scripts de la primera version y se declara explicitamente que no hay pesos.
- Resultado negativo documentado: el ajuste fino con 60 ejemplos no mejoro la tasa de correccion exacta y aumento las devoluciones sin cambios.
- Dataset de entrenamiento muy pequeno (60 ejemplos), lo que limita la generalizacion.
- Evaluacion reducida a 20 casos y a un unico lenguaje (Python).
- No se documentan sesgos, riesgo de alucinacion ni restricciones adicionales mas alla de la licencia MIT.
- El proyecto se ha trasladado a GitHub; los scripts de este repositorio se mantienen solo como referencia y pueden estar desactualizados.
- La licencia del modelo base (CodeLlama) debe verificarse por separado para uso comercial, ya que la licencia MIT del repositorio no cubre necesariamente los pesos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alezz12/FineTune-CodeLLaMA-Debugger
- Proyecto en GitHub: https://github.com/Aalezz/FineTune-CodeLLaMA-Debugger
- Sitio del autor: https://aalezz.github.io
- Modelo base: https://huggingface.co/codellama/CodeLlama-7b-Instruct-hf
