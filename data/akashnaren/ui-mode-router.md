# akashnaren/ui-mode-router

## Resumen

`ui-mode-router` es un clasificador de texto de cuatro clases construido con scikit-learn y serializado con joblib. No es un modelo de lenguaje: es un pipeline de regresión logística (con el preprocesado de texto que corresponda dentro del pipeline) que asigna una petición breve del usuario a una de cuatro etiquetas de interfaz de agente: `cli`, `structured_api`, `dom_click` o `form`. Lo publica Akash Premkumar (usuario `akashnaren` de Hugging Face) bajo licencia Apache-2.0.

El problema que aborda es el enrutamiento de intenciones en sistemas de agentes: dado un enunciado corto en inglés, decidir qué modalidad de interacción conviene emplear para ejecutar la tarea (una orden de shell, una llamada a API estructurada, un clic en el DOM o el relleno de un formulario). Es un artefacto de laboratorio de tamaño mínimo, entrenado sobre 80 filas y evaluado sobre 20, ambas procedentes de trazas SFT sintéticas del dataset `akashnaren/agent-ui-sft`.

Su relevancia es acotada y el propio autor la delimita: se trata de una demostración de concepto para el patrón «elige una interfaz de herramienta barata y luego llama a la herramienta», no de un componente listo para producción. No guarda relación con los pesos de modelos como Kimi; solo comparte la idea de producto. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con regresión logística (clasificador lineal); preprocesado de texto no detallado en la model card |
| Parametros totales | no disponible (modelo lineal; el número de coeficientes depende del vocabulario y no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el modelo procesa cadenas cortas de petición de usuario, sin ventana documentada |
| Tipos de cuantizacion | no aplica; artefacto `model.joblib` en precisión nativa de scikit-learn |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.joblib` (joblib/pickle); el Space estático exporta los pesos a JSON para la demo en navegador |

## Arquitectura y entrenamiento

El modelo es un pipeline clásico de scikit-learn cuyo estimador final es una regresión logística multinomial de cuatro clases. La model card no detalla el vectorizador ni los hiperparámetros concretos del pipeline; solo indica que se serializa como `model.joblib` y que se carga con `joblib.load`. No hay transformer, ni atención, ni capa neuronal: es un clasificador lineal sobre representación de texto.

El entrenamiento usa 80 filas del split de entrenamiento del dataset `akashnaren/agent-ui-sft`, con etiquetas tomadas del campo `ui_mode` de trazas SFT **sintéticas**. La evaluación se realiza sobre 20 filas reservadas del mismo dataset. No se documenta número de tokens, composición del corpus, ni fases de RLHF o DPO (no aplican a este tipo de modelo). El autor advierte explícitamente de que no se ha realizado ningún estudio de calibración ni evaluación fuera de dominio.

## Capacidades

- Clasificación de texto en cuatro clases cerradas: `cli`, `structured_api`, `dom_click` y `form`.
- Salida de probabilidades por clase mediante `predict_proba`, útil para umbrales o desempates en un enrutador.
- Enrutamiento de peticiones breves en inglés hacia la modalidad de interfaz de agente más adecuada.
- Integración trivial en Python: carga con joblib o descarga desde el Hub con `hf_hub_download`, y helper de línea de comandos `infer.py`.
- No soporta tool calling, generación de texto, razonamiento multi-paso, visión, audio ni modo de pensamiento; es exclusivamente un clasificador.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Enrutador de intenciones en un agente de operaciones: dado un enunciado como «list failed workflow runs», el clasificador decide si despachar a una orden CLI o a una llamada de API estructurada antes de invocar la herramienta real, reduciendo el coste frente a consultar un LLM para esa decisión.
- Selección de modalidad en asistentes de navegador: peticiones como «open the Metrics tab on the lab dashboard I already have loaded» se clasifican como `dom_click`, lo que permite al agente elegir la estrategia de interacción con la página sin un modelo generativo.
- Automatización de relleno de formularios: peticiones del tipo «create a public dataset titled X with license Apache 2.0» se enrutan a `form`, activando la ruta de completado de campos estructurados.
- Componente de bajo coste en pipelines de agentes: al ser un modelo lineal con inferencia en CPU y milisegundos, sirve como primera etapa de un sistema en cascada que solo escale a un LLM cuando la confianza sea baja.
- Filtrado y etiquetado de trazas: clasificar logs de interacción agente-usuario para analizar qué modalidades de interfaz se solicitan con más frecuencia en un conjunto de datos propio.
- Prototipado y docencia: ejemplo mínimo y reproducible de enrutamiento de intenciones con scikit-learn, útil para demostrar el patrón «interfaz barata primero, herramienta después» en un curso o taller.

## Benchmarks y rendimiento

Los únicos datos publicados están en `metrics.json` del repositorio:

| Metrica | Valor | Ambito |
|---|---|---|
| `n_train` | 80 | Filas de entrenamiento del split SFT |
| `n_test` | 20 | Filas reservadas del split SFT |
| `test_accuracy` | 1,0 | Accuracy sobre las 20 filas reservadas |

El autor califica este resultado de frágil y advierte de que no debe citarse como benchmark público: se obtiene sobre 20 filas sintéticas del mismo dataset y distribución. No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar, ni comparación con alternativas.

## Requisitos de hardware

- VRAM: 0 GB; la inferencia se ejecuta en CPU.
- GPU: no necesaria; funciona en cualquier máquina capaz de ejecutar Python y scikit-learn.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y entornos serverless gratuitos.
- Despliegue: carga directa con `joblib` en un script Python, helper `infer.py` por línea de comandos, o exportación a JSON para demos estáticas en navegador (como el Space del autor). No aplican vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo neuronal de pesos.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del estimador (regresión logística sobre cadenas cortas) la inferencia es del orden de milisegundos en CPU, aunque el autor no publica cifras.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Como referencia cualitativa, un enrutador de intenciones basado en un LLM pequeño (por ejemplo, un modelo de menos de 1 000 millones de parámetros ejecutado en CPU o GPU) ofrecería mayor robustez fuera de dominio y capacidad multilingüe, a cambio de mayor latencia y coste; un clasificador de intenciones entrenado con más datos y validación cruzada sería la alternativa natural en producción. No se dispone de parámetros, contexto ni rendimiento de esas alternativas en esta ficha, por lo que la comparación cuantitativa figura como no disponible.

| Criterio | ui-mode-router | Alternativa con LLM pequeño | Clasificador entrenado con datos reales |
|---|---|---|---|
| Parametros | Lineal, no publicado | Cientos de millones | Depende del vectorizador |
| Contexto | Cadenas cortas | Miles de tokens | Cadenas cortas |
| Rendimiento | 1,0 en 20 filas sintéticas | No disponible | No disponible |
| Licencia | Apache-2.0 | Variable | Variable |
| Coste de inferencia | CPU, milisegundos | CPU/GPU, mayor | CPU, milisegundos |

## Limitaciones y advertencias

- Modelo de juguete: cuatro clases entrenadas con 100 cadenas sintéticas en inglés; la accuracy de 1,0 sobre 20 filas reservadas es esperablemente frágil fuera de esa distribución.
- Sin evaluación fuera de dominio ni estudio de calibración; las probabilidades de `predict_proba` no están calibradas para umbrales de producción.
- Solo inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Riesgo de clasificación errónea ante peticiones ambiguas, largas o con jerga no representada en el corpus sintético.
- No es un modelo generativo: no puede explicar su decisión ni razonar; solo emite una etiqueta y probabilidades.
- Licencia Apache-2.0, que permite uso comercial y modificación con atribución; aun así, el autor desaconseja implícitamente su uso en producción sin reentrenamiento y validación propios.
- El Space asociado es estático y exporta los pesos a JSON; no se emplean Gradio Spaces en esa cuenta de nivel gratuito, según el README del Space.
- Las etiquetas provienen de trazas sintéticas, no del conjunto de preferencias humanas `agent-ui-human`, que es un artefacto separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashnaren/ui-mode-router
- Dataset de entrenamiento: https://huggingface.co/datasets/akashnaren/agent-ui-sft
- Preferencias humanas (tema relacionado, datos distintos): https://huggingface.co/datasets/akashnaren/agent-ui-human
- Puntuaciones de eficiencia: https://huggingface.co/datasets/akashnaren/agent-ui-efficiency-scores
- Pares de modos (preferencias por pares): https://huggingface.co/datasets/akashnaren/agent-ui-mode-pairs
- Space de demostración: https://huggingface.co/spaces/akashnaren/agent-ui-router
- Colección del laboratorio: https://huggingface.co/collections/akashnaren/agent-ui-lab-6a9a8e06fec692165b0b3c07
- Métricas: https://huggingface.co/akashnaren/ui-mode-router/raw/main/metrics.json
- Sitio personal del autor: https://akashnaren.github.io/
- ORCID: https://orcid.org/0009-0001-8877-9527
- Perfil en Cursor: https://cursor.com/@akashpn
