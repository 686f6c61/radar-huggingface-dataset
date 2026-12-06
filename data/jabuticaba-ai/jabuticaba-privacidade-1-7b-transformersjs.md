# jabuticaba-ai/jabuticaba-privacidade-1.7b-transformersjs

## Resumen

Jabuticaba Privacy 1.7B (Transformers.js) es un modelo especializado en clasificación y decisión sobre textos de políticas de privacidad, desarrollado por jabuticaba-ai. Se construye como un derivado cuantizado del modelo base EuroLLM-1.7B-Instruct del proyecto UTTER, y su función principal no es la generación libre de texto, sino responder preguntas estructuradas de tipo elección múltiple (por ejemplo, si un fragmento de política de privacidad menciona los destinatarios de los datos) mediante una "cabeza de decisión" entrenada específicamente para ello.

El modelo implementa una arquitectura de doble sistema (System 1 / System 2): un primer paso rápido de decisión tipada que devuelve una opción, una confianza y un margen, y un segundo paso generativo que, si el margen es bajo, produce una explicación en lenguaje natural usando los mismos pesos. Esta separación sigue la idea del "margin gate" del proyecto CT0 de Alias Robotics y se apoya en la receta de la cabeza pointer de Kev.

Es relevante porque está empaquetado en formato ONNX int4 para ejecutarse íntegramente en el navegador mediante Transformers.js y WebGPU, lo que permite procesar textos regulatorios (RGPD, LGPD) sin enviar datos a un servidor. El repositorio ocupa 1,3 GB y declara idiomas inglés y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EuroLLM-1.7B-Instruct) con cabeza de decisión adicional sobre hidden states |
| Parametros totales | 1,7 mil millones (modelo base); tamaño de la cabeza de decisión no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (ONNX q4) |
| Idiomas soportados | inglés (en), portugués (pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`onnx/model_q4.onnx`), manifiestos JSON (`manifest.json`, `manifest.pt.json`), cabezas en `heads/` |

## Arquitectura y entrenamiento

El modelo parte de EuroLLM-1.7B-Instruct, un transformer decoder-only de 1,7 mil millones de parámetros. Sobre él se añade una cabeza de decisión (pointer head) que se aplica a los hidden states en posiciones de lectura concretas y produce una distribución softmax sobre las opciones de la pregunta. La receta de entrenamiento de esta cabeza proviene de Kev, y la separación System 1 / System 2 con compuerta por margen sigue la idea de CT0 de Alias Robotics.

Los datos de entrenamiento incluyen el corpus GDPR-Transparency-200 (GPL-3.0), el corpus Claudinha para LGPD (CC BY 4.0) y datos sintéticos Kev (legacy_policy, compositional) generados con código Apache-2.0. El modelo base es Apache-2.0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es el empaquetado ONNX int4 con la dimensión de cabeza del KV cache fijada en el grafo para compatibilidad con Transformers.js, junto con la paridad verificada frente a la build de referencia ONNX Runtime GenAI.

## Capacidades

- Decisión tipada sobre textos de privacidad: responde preguntas de elección múltiple con opción, confianza y margen.
- Clasificación de cláusulas regulatorias en el contexto de RGPD y LGPD.
- Generación de explicaciones en lenguaje natural sobre la decisión tomada (System 2).
- Soporte de preguntas con criterios y etiquetas definidas en el manifiesto (`lab`).
- Ejecución en navegador mediante Transformers.js con WebGPU y fallback a WASM/CPU.
- Multilingüe limitado a inglés y portugués.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta visión, audio ni modo thinking explícito.

## Casos de uso

- Auditoría de políticas de privacidad en el navegador: una aplicación web puede cargar el modelo y evaluar si un fragmento de política menciona destinatarios de datos, sin enviar el texto a un servidor, gracias a la ejecución local vía WebGPU.
- Cumplimiento RGPD en herramientas internas: integración en un panel que marque cláusulas que abordan la compartición con terceros, usando la cabeza de decisión para obtener una respuesta estructurada y el margen como indicador de revisión humana.
- Cumplimiento LGPD en portugués: uso del manifiesto `manifest.pt.json` para preguntas equivalentes sobre políticas en portugués, aprovechando el corpus Claudinha.
- Revisión asistida con doble sistema: cuando el margen es inferior a un umbral (por ejemplo 0,2), el modelo genera una explicación de dos frases para que un revisor humano entienda la decisión.
- Clasificación por lotes en el cliente: procesar múltiples fragmentos de una política en una pestaña del navegador, con un coste medido de 0,15 s por decisión en WebGPU y 2,7 s en CPU WASM.
- Filtrado previo en pipelines de anonimización: usar la decisión tipada para etiquetar secciones antes de aplicar reglas de redacción o enmascarado.
- Investigación sobre decisiones tipadas: servir como banco de pruebas para estudiar la separación System 1 / System 2 y la calibración por margen en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí reporta mediciones de paridad y latencia: en Node CPU (onnxruntime-node 1.30.0, transformers.js 4.3.1) sobre 20 prompts de comprobación, la diferencia máxima de hidden states y de probabilidades de cabeza fue 0, y las decisiones coincidieron 20/20 con la build GenAI. En Chrome 157 WebGPU (Apple M2 Pro) las decisiones también coincidieron 20/20. La latencia medida fue de 0,15 s por decisión en WebGPU (memoria de página 0,2 GB) y 2,7 s en CPU WASM (memoria de página 2,9 GB, pico de pestaña 4,1 GB durante la carga).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,3 GB y los pesos son int4.
- GPU recomendadas: no se especifican; la model card valida WebGPU en Apple M2 Pro.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de 1,7B en int4 y ejecutarse en navegador.
- Opciones de despliegue: Transformers.js (WebGPU o WASM), ONNX Runtime GenAI (build de referencia), y la librería `s1s2` (`@s1s2/web`).
- Latencia: 0,15 s por decisión en WebGPU y 2,7 s en CPU WASM en el hardware medido; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jabuticaba-privacidade-1.7b-transformersjs | 1,7B | no disponible | GPL-3.0 | ONNX int4 | Especializado en privacidad, ejecución en navegador |
| jabuticaba-privacidade-1.7b | 1,7B | no disponible | GPL-3.0 | ONNX Runtime GenAI | Build de referencia del mismo especialista |
| utter-project/EuroLLM-1.7B-Instruct | 1,7B | no disponible | Apache-2.0 | safetensors | Modelo base, generación general |
| eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-ONNX-transformersjs-S1S2 | 1,7B | no disponible | no disponible | ONNX int4 | Publicación alternativa del mismo especialista |

## Limitaciones y advertencias

- La cabeza de decisión está en archivos separados (`heads/`) y Transformers.js por sí solo no los lee; es necesario usar `s1s2`.
- `pipeline("decision")` lee logits de etiquetas de opción, no la cabeza entrenada; en las pruebas coincide con la cabeza solo en 11 de 20 prompts, por lo que se recomienda `s1s2`.
- La dimensión de cabeza del KV cache está fijada en el grafo, lo que limita la flexibilidad de configuración.
- Idiomas limitados a inglés y portugués; no cubre castellano.
- Riesgo de alucinación en el paso generativo (System 2); la decisión tipada debe validarse con el margen.
- Licencia GPL-3.0 por los datos GDPR-Transparency-200; restringe el uso comercial propietario y exige cumplir las atribuciones de los datos Claudinha (CC BY 4.0), Kev y el modelo base.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los 20 prompts de comprobación.
- El umbral de margen (0,2) es un ejemplo; debe calibrarse por caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-1.7b-transformersjs
- Build de referencia: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-1.7b
- Publicación alternativa: https://huggingface.co/eduardoworrel/EuroLLM-1.7B-GDPR-LGPD-ONNX-transformersjs-S1S2
- Modelo base: https://huggingface.co/utter-project/EuroLLM-1.7B-Instruct
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- Código de decisión s1s2: https://github.com/eduardoworrel/s1s2/blob/1ecbd80d380a78d43056fa10e0c95745261194a5/src/decide.ts#L85-L139
- PR de Transformers.js: https://github.com/huggingface/transformers.js/pull/1943
- GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha: https://zenodo.org/records/13371639
- Kev: https://github.com/jaredpalmer/kev
- alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper Browser Immune System: arXiv 2611.15302
