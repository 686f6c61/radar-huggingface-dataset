# Kxngh/LFM2.5-350M-rbac7-ONNX-web

## Resumen

LFM2.5-350M-rbac7-ONNX-web es una adaptación del modelo base LiquidAI/LFM2.5-350M, desarrollado por el usuario Kxngh, especializada en tool calling para un agente de datos basado en roles (RBAC) y con entrenamiento adicional en preguntas aritméticas. El modelo se distribuye exclusivamente en formato ONNX, preparado para su ejecución en el navegador mediante onnxruntime-web, con dos variantes: un grafo q8 para WebGPU y un grafo int8 dinámico por canal para WASM.

El modelo hereda la arquitectura y el tamaño del LFM2.5-350M de LiquidAI (aproximadamente 350 millones de parámetros), pero no se dispone de información detallada sobre la arquitectura interna, la longitud de contexto o la composición del dataset de entrenamiento en la información proporcionada. Su relevancia radica en que demuestra un caso de despliegue de un modelo de lenguaje pequeño directamente en el cliente web, sin necesidad de servidor, orientado a tareas de agente con control de acceso.

La licencia es la LFM Open License v1.0, heredada del modelo base, lo que impone restricciones específicas para uso comercial. El repositorio ocupa 0,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5-350M de LiquidAI; pesos en ONNX) |
| Parametros totales | no disponible (el nombre del modelo base indica 350M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (WebGPU) e int8 dinamico por canal (WASM) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | ONNX (onnxruntime-web) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base LFM2.5-350M en la información proporcionada. El autor indica que se trata de un fine-tune del modelo LiquidAI/LFM2.5-350M, entrenado para tool calling en un agente de datos basado en roles, con entrenamiento adicional en preguntas aritméticas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable es la exportación a ONNX en dos grafos diferenciados: uno cuantizado a q8 para ejecución en WebGPU y otro con cuantización int8 dinámica por canal para ejecución en WASM. Esta doble variante permite desplegar el modelo en navegadores con distintos niveles de aceleración hardware, sin infraestructura de servidor.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base.
- Tool calling / function calling, con fine-tune específico para un agente de datos basado en roles (RBAC).
- Razonamiento aritmético reforzado mediante entrenamiento adicional en preguntas aritméticas.
- Ejecución en navegador mediante onnxruntime-web, con soporte para WebGPU y WASM.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Agente de datos con control de acceso en el navegador: el fine-tune RBAC permite que el modelo gestione consultas y llamadas a herramientas respetando roles de usuario, ejecutándose íntegramente en el cliente mediante WebGPU o WASM.
- Asistente web sin backend: al distribuirse como ONNX para onnxruntime-web, puede integrarse en aplicaciones web estáticas que no dispongan de servidor de inferencia.
- Cálculo aritmético asistido en interfaces web: el entrenamiento adicional en aritmética lo hace adecuado para tareas de cálculo embebidas en formularios o paneles de datos.
- Demostraciones y prototipos de agentes: su reducido tamaño (350M) y su empaquetado ONNX facilitan prototipar flujos de tool calling en el navegador sin coste de infraestructura.
- Aplicaciones de privacidad por diseño: al ejecutarse en el cliente, los datos del usuario no abandonan el navegador, lo que encaja en escenarios con requisitos de confidencialidad.
- Formación y experimentación: sirve como ejemplo reproducible de fine-tune y exportación ONNX de un modelo pequeño para despliegue web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en navegador, el consumo depende del grafo ONNX y del backend (WebGPU o WASM).
- GPU recomendadas: no disponible; WebGPU requiere un navegador y una GPU compatibles.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base (350M) y la cuantización q8/int8, aunque no se confirma en la información disponible.
- Opciones de despliegue: onnxruntime-web (WebGPU y WASM).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-350M-rbac7-ONNX-web | no disponible (base 350M) | no disponible | ONNX | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M (segun nombre) | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |
| Otros modelos pequenos para navegador | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este fine-tune.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: la LFM Open License v1.0 puede imponer condiciones para uso comercial; debe revisarse el enlace de licencia antes de desplegar en producción.
- El fine-tune está orientado a un caso concreto (agente de datos RBAC y aritmética), por lo que su rendimiento en tareas generales puede diferir del modelo base.
- El repositorio no registra descargas ni likes, y no hay evidencia de validación por parte de la comunidad.
- La ejecución en navegador depende de la disponibilidad de WebGPU o del rendimiento de WASM, que puede ser limitado en dispositivos de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kxngh/LFM2.5-350M-rbac7-ONNX-web
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
