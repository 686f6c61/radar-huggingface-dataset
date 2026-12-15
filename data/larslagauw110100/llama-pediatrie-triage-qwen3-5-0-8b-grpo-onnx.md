# larslagauw110100/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX

## Resumen

Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX es una version cuantizada a 4 bits en formato ONNX del modelo Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO, desarrollada por el usuario larslagauw110100 para su ejecucion en navegador mediante Transformers.js. El modelo original parte de la arquitectura Qwen3.5 de 0,8B parametros y ha sido ajustado con SFT y GRPO (Group Relative Policy Optimization) para una tarea muy concreta: el triaje pediatrico en neerlandes (incluyendo variante flamenca).

El problema que aborda es la clasificacion de urgencia en mensajes de padres o cuidadores sobre sintomas de ninos, devolviendo un nivel de urgencia (por ejemplo, U2 o U5 en los ejemplos de la model card). Es relevante porque demuestra el despliegue de un modelo medico especializado completamente en el cliente (navegador), sin servidor, gracias a la cuantizacion 4-bit y al backend WebGPU de Transformers.js.

Se trata de un modelo de investigacion, no un dispositivo medico. La model card advierte explicitamente de que no debe usarse para decidir si un nino necesita atencion medica. El repo ocupa 1,0 GB e incluye dos ficheros ONNX: uno para WebGPU en navegador y otro para onnxruntime en CPU con Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer causal, embeddings atados) |
| Parametros totales | 0,8B (aproximadamente, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit block quantizer de onnxruntime (asimétrico, bloque 32); ficheros q4 y q4f16 |
| Idiomas soportados | neerlandes (nl), incluyendo flamenco |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4.onnx y model_q4f16.onnx) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-0.8B en su variante de texto (Qwen3_5ForCausalLM con embeddings atados). Sobre el se aplico un ajuste fino supervisado (SFT) seguido de GRPO, un metodo de optimizacion de politica con refuerzo, para especializarlo en triaje pediatrico en neerlandes. Los datos de entrenamiento provienen del dataset Michiel1/pediatrie-triage-nl, y las etiquetas de entrenamiento se generaron con Llama-3.3-70B-Instruct, segun indica el aviso LLAMA_3.3_NOTICE.txt.

La version ONNX se construye reutilizando el grafo de onnx-community/Qwen3.5-0.8B-Text-ONNX y sustituyendo las 150 proyecciones que LoRA modifico durante SFT y GRPO (in_proj_qkv, in_proj_z, out_proj, q/k/v/o_proj, gate/up/down_proj) por los pesos del modelo bf16 fusionado, recuantizados con el cuantizador 4-bit por bloques de onnxruntime. Embeddings, normalizaciones y el resto de pesos no entrenados se mantienen tal cual. El autor verifico que recuantizar un peso no modificado reproduce el grafo base (99,8 % de bytes identicos y mismas escalas) y que el modelo q4 en CPU coincide con la ejecucion de evaluacion en 4 de 5 casos de desarrollo.

## Capacidades

- Generacion de texto conversacional en neerlandes orientada a triaje pediatrico.
- Clasificacion de urgencia: devuelve niveles de urgencia (U2, U5, etc.) a partir de mensajes de sintomas.
- Comprension de mensajes de padres o cuidadores sobre sintomas infantiles.
- Ejecucion en navegador mediante Transformers.js con backend WebGPU.
- Ejecucion en CPU con onnxruntime en Python (fichero q4).
- Modo de razonamiento: la model card indica que debe usarse con el razonamiento desactivado (etiquetas think deshabilitadas).
- No se documentan capacidades de tool calling, agentes, vision, audio ni matematicas avanzadas.

## Casos de uso

- Demo interactiva en navegador: el modelo alimenta el Space larslagauw110100/pediatrie-triage-demo, permitiendo probar el triaje pediatrico sin servidor gracias al fichero q4f16 y WebGPU.
- Prototipado clinico de investigacion: investigadores pueden evaluar la clasificacion de urgencia en mensajes reales de padres en neerlandes sin infraestructura de GPU, usando el fichero q4 en CPU con onnxruntime.
- Aplicaciones web de salud infantil para padres: integracion en una pagina estatica que clasifique sintomas y oriente sobre el nivel de urgencia, con la advertencia de que no sustituye atencion medica.
- Filtrado previo en servicios de teleasistencia pediatrica: usar el modelo como primera capa de clasificacion de mensajes entrantes en neerlandes para priorizar los casos mas urgentes antes de revision humana.
- Investigacion sobre despliegue de LLM medicos en el cliente: sirve como caso de estudio de cuantizacion 4-bit ONNX y ejecucion WebGPU en navegador.
- Educacion y formacion de personal sanitario: simulacion de casos de triaje pediatrico con mensajes en flamenco o neerlandes estandar para practicar la asignacion de niveles de urgencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona comprobaciones internas: el modelo q4 en CPU dio la misma urgencia que la ejecucion de evaluacion en 4 de 5 casos de desarrollo, y el modelo q4f16 en el Space (WebGPU) respondio a los dos mensajes de ejemplo como se esperaba (U2 y U5).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repo completo ocupa 1,0 GB y los ficheros ONNX 4-bit son de unos cientos de MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el fichero q4f16 en navegador; en Python, onnxruntime en CPU es suficiente (asi se probo).
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con WebGPU, y tambien en CPU.
- Opciones de despliegue: Transformers.js con WebGPU en navegador; onnxruntime en Python en CPU. El backend WASM de onnxruntime-web no soporta GatherBlockQuantized, por lo que en navegador debe usarse WebGPU.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX (este) | 0,8B | no disponible | Triaje pediatrico en neerlandes | Apache-2.0 | ONNX, Transformers.js |
| Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO | 0,8B | no disponible | Triaje pediatrico en neerlandes | Apache-2.0 | Modelo base bf16 |
| onnx-community/Qwen3.5-0.8B-Text-ONNX | 0,8B | no disponible | Generacion de texto general | no disponible | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card advierte explicitamente de que NO es un dispositivo medico y no debe usarse para decidir si un nino necesita atencion medica. En caso de emergencia, llamar al 112.
- Riesgo de alucinacion: al ser un modelo de 0,8B especializado, puede producir clasificaciones de urgencia incorrectas; las pruebas internas muestran coincidencia en 4 de 5 casos de desarrollo, lo que implica un 20 % de discrepancia en esa muestra.
- Idioma: solo soporta neerlandes (incluido flamenco); no hay datos de rendimiento en otros idiomas.
- Contexto: la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0, pero las etiquetas de entrenamiento provienen de Llama-3.3-70B-Instruct, por lo que aplica el aviso LLAMA_3.3_NOTICE.txt y las condiciones de la licencia de Llama 3.3.
- Compatibilidad en navegador: el backend WASM de onnxruntime-web no soporta GatherBlockQuantized; es obligatorio usar WebGPU en navegador.
- Uso obligatorio de prompt especifico: debe usarse el prompt de triage_prompt.py del modelo base y con el razonamiento desactivado (etiquetas think deshabilitadas); no hacerlo puede degradar los resultados.
- Caveat de produccion: no apto para uso clinico real sin validacion externa y supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/larslagauw110100/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO-ONNX
- Modelo base: https://huggingface.co/Michiel1/Llama-pediatrie-triage-Qwen3.5-0.8B-GRPO
- Grafo ONNX de referencia: https://huggingface.co/onnx-community/Qwen3.5-0.8B-Text-ONNX
- Demo Space: https://huggingface.co/spaces/larslagauw110100/pediatrie-triage-demo
- Codigo: https://github.com/MichielDan/pediatrie-triage
- Dataset: Michiel1/pediatrie-triage-nl (referenciado en la model card)
