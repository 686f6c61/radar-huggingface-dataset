# eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2

## Resumen

Qwen3-1.7B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2 es un modelo especializado derivado de Qwen/Qwen3-1.7B, publicado por el usuario eduardoworrel. No es un modelo conversacional de propósito general: es un clasificador de decisiones tipadas ("typed decisions") entrenado con cabezas específicas sobre tres tareas concretas (ContractNLI para inferencia de cláusulas contractuales, CLINC150 para clasificación de intenciones con detección de out-of-scope, y SIB-200 para clasificación temática multilingüe). Esta build concreta es la variante empaquetada para WebLLM/MLC con cuantización q4f16_1, pensada para ejecutarse en el navegador mediante WebGPU.

El modelo sigue el paradigma "System 1 / System 2" (S1S2): un modelo dual que separa respuestas rápidas e intuitivas de decisiones deliberadas con margen de confianza. La build incluye manifiestos por tarea (`manifest.cnli.json`, `manifest.clinc.json`, `manifest.sib_en.json`, `manifest.sib_pt.json`) y expone una lectura basada en logits de etiqueta en lugar de la cabeza entrenada, porque WebLLM solo expone los logits del modelo base.

Es relevante ahora porque demuestra un patrón práctico de despliegue de clasificadores especializados en el cliente (navegador, sin servidor), con cuantización int4 y un formato de pesos compatible con WebLLM 0.2.86. El autor indica que la build de referencia es la variante ONNX GenAI int4; esta build MLC es una alternativa para aplicaciones que ya embarcan WebLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabezas de clasificación LoRA fusionadas; empaquetado para MLC/WebLLM |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en `gen_config`, prefill chunk 1024) |
| Tipos de cuantizacion | q4f16_1 (int4 con escala fp16); la build de referencia es ONNX GenAI int4 |
| Idiomas soportados | no disponible en la model card; las tareas cubren inglés (ContractNLI, CLINC150, SIB-200 English) y portugués (SIB-200 Portuguese) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | MLC (`mlc-chat-config.json`, `params_shard_*.bin`, `tensor-cache.json`), tokenizer y `model-lib.wasm`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros, sobre el que se han fusionado (bf16) las cabezas LoRA publicadas. El pipeline de conversión es: base + LoRA fusionada en bf16, después `mlc_llm convert_weight --quantization q4f16_1` y `gen_config` con contexto 4096 y prefill chunk 1024 para coincidir con la librería prebuilt de WebLLM. La receta de entrenamiento de las cabezas y el "pointer head" proviene del proyecto Kev (Apache-2.0); la idea de split System 1 / System 2 y la compuerta de margen provienen de CT0 de Alias Robotics.

Los datos de entrenamiento son tres conjuntos públicos: ContractNLI (Koreeda y Manning, 2021; CC BY 4.0), CLINC150 (Larson et al., 2019; CC BY 3.0) y SIB-200 (Adelani et al., 2024; CC BY-SA 4.0). La licencia ShareAlike de SIB-200 obliga a que el modelo derivado sea CC BY-SA 4.0. No se detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO.

La innovación técnica destacable es el esquema de lectura: como WebLLM solo expone logits, esta build responde leyendo el logit del token de la opción (" A", " B", ... o " Yes"/" No") tras la señal de respuesta, en lugar de usar la cabeza entrenada. El autor advierte que la lectura por logits de etiqueta y la cabeza entrenada a menudo discrepan en este especialista (GenAI logits vs GenAI head: CLINC150 10/30, ContractNLI 11/20), por lo que es una lectura distinta, no una copia de la referencia.

## Capacidades

- Clasificación de inferencia de cláusulas contractuales (ContractNLI): determinar si un contrato implica, contradice o no menciona una hipótesis dada.
- Clasificación de intenciones con detección de out-of-scope (CLINC150): distinguir consultas dentro del dominio de las que no lo están.
- Clasificación temática multilingüe (SIB-200): etiquetado de temas en inglés y portugués.
- Decisiones tipadas con salida estructurada: `choice`, `confidence` y `margin` por respuesta.
- Paradigma System 1 / System 2 con compuerta de margen para decisiones deliberadas.
- Ejecución en navegador vía WebLLM 0.2.86 y WebGPU, sin backend servidor.
- Soporte de prompts de hasta 4096 tokens.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes según la información disponible.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Revisión automatizada de contratos en el navegador: dado el texto de un NDA y una hipótesis, el modelo devuelve si el contrato la implica, la contradice o no la menciona, con confianza y margen. Adecuado porque el contexto de 4096 tokens cubre contratos cortos y la inferencia ocurre en el cliente sin enviar el documento a un servidor.
- Triaje de consultas de soporte: CLINC150 permite clasificar la intención del usuario y detectar consultas fuera de alcance antes de escalar a un agente humano, reduciendo falsos positivos con la compuerta de margen.
- Enrutado de tickets en aplicaciones web: el modelo puede etiquetar temas con SIB-200 (inglés y portugués) para dirigir tickets al equipo adecuado, ejecutándose en el navegador del operador.
- Asistentes embebidos con privacidad por diseño: al correr en WebGPU dentro del navegador, los datos del usuario no salen del dispositivo, lo que encaja en dominios regulados (legal, salud) donde el envío a la nube es problemático.
- Clasificación de documentos en extensiones de navegador: una extensión puede cargar el modelo y clasificar páginas o correos localmente, con latencia de cientos de milisegundos a pocos segundos por decisión según la tarea.
- Evaluación de pipelines de decisión S1/S2: el modelo sirve como banco de pruebas para comparar lectura por logits frente a cabeza entrenada en tareas de clasificación con margen, útil para investigadores que estudian calibración y abstención.
- Moderación de contenido en cliente: CLINC150 out-of-scope puede adaptarse para marcar consultas fuera de política antes de invocar un LLM mayor, ahorrando coste de inferencia.

## Benchmarks y rendimiento

Paridad medida en Chrome, WebGPU, Apple M2 Pro, sobre ítems de desarrollo (no de test), con los mismos prompts y la misma lectura por logits de etiqueta salvo indicación. "Unquantized" = modelo fusionado en PyTorch fp32.

| Tarea | Ítems | Esta build = unquantized | GenAI int4 = unquantized | Esta build = GenAI (logits) | Esta build = GenAI (cabeza) | Mediana ms por decisión |
|---|---|---|---|---|---|---|
| CLINC150 out-of-scope | 30 | 22/30 | 20/30 | 22/30 | 8/30 | 1161 |
| ContractNLI | 20 | 16/20 | 14/20 | 11/20 | 11/20 | 5671 |
| SIB-200 English | 20 | 19/20 | 19/20 | 18/20 | 19/20 | 282 |
| SIB-200 Portuguese | 20 | 18/20 | 18/20 | 17/20 | 17/20 | 344 |

Frente al modelo sin cuantizar, esta build y la GenAI int4 son aproximadamente igual de cercanas (75 vs 71 de 90 ítems). Difieren a menudo entre sí en CLINC150 y ContractNLI, donde los márgenes entre logits de etiqueta son pequeños. La lectura por logits y la cabeza entrenada discrepan con frecuencia. No se publican resultados de MMLU, HumanEval ni GSM8K, que no son aplicables a este especialista.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.0 GB en q4f16_1; en WebGPU la memoria la gestiona el navegador, no hay VRAM de GPU dedicada en el sentido tradicional.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Chrome). El autor reporta mediciones en Apple M2 Pro; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumidor: sí, al ser 1.7B en int4 y ejecutarse en el navegador; se espera que funcione en GPUs integradas y dedicadas modernas con WebGPU.
- Opciones de despliegue: WebLLM 0.2.86 (`@mlc-ai/web-llm`) con WebGPU, a través del paquete `@s1s2/web`. No se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI para este formato MLC.
- Latencia: medianas por decisión de 282 ms (SIB-200 English), 344 ms (SIB-200 Portuguese), 1161 ms (CLINC150) y 5671 ms (ContractNLI) en M2 Pro. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Esta build (Qwen3-1.7B + LoRA S1S2, MLC q4f16_1) | 1.7B | 4096 | CC BY-SA 4.0 | MLC/WebLLM | Clasificador especializado en navegador |
| eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2 | 1.7B | no disponible | no disponible | ONNX GenAI int4 | Build de referencia del mismo especialista |
| Qwen/Qwen3-1.7B (base) | 1.7B | 32768 (según Qwen3) | Apache-2.0 | safetensors, GGUF | LLM generalista |
| aliasrobotics/alias3-web | no disponible | no disponible | no disponible | no disponible | Precursor del patrón S1/S2 web |

La comparación con el base Qwen3-1.7B es la más informativa: el base es generalista y conversacional, mientras que esta build es un clasificador restringido a tres tareas, con menor contexto efectivo (4096 frente a la ventana nativa de Qwen3) pero con salida estructurada y calibración por margen.

## Limitaciones y advertencias

- No es un modelo conversacional: solo responde a las tareas del manifiesto (cnli, clinc, sib_en, sib_pt). Usarlo fuera de ellas produce salidas sin sentido.
- La lectura por logits de etiqueta no equivale a la cabeza entrenada; el autor documenta discrepancias sustanciales (CLINC150 10/30, ContractNLI 11/20). No debe tratarse como sustituto de la build de referencia.
- Los benchmarks son sobre ítems de desarrollo, no de test, con muestras pequeñas (20-30 ítems), por lo que la incertidumbre estadística es alta.
- Riesgo de alucinación en la generación libre: aunque el formato restringe la respuesta a opciones fijas, la lectura de logits puede degradarse si el prompt no respeta el orden de opciones del manifiesto.
- La licencia CC BY-SA 4.0 impone ShareAlike: las obras derivadas deben distribuirse bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Idiomas: solo se documentan inglés y portugués para SIB-200; el resto de idiomas de Qwen3 no están validados para estas tareas.
- Latencia alta en ContractNLI (5,7 s por decisión en M2 Pro), lo que limita su uso interactivo en contratos largos.
- Dependencia de WebLLM 0.2.86 y WebGPU: navegadores sin WebGPU no pueden ejecutarlo.
- El repo no incluye safetensors ni GGUF, por lo que no se puede cargar en vLLM, llama.cpp u Ollama sin reconversión.
- No se documentan sesgos específicos del especialista; hereda los del base Qwen3-1.7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-MLC-q4f16_1-S1S2
- Build de referencia ONNX GenAI int4: https://huggingface.co/eduardoworrel/Qwen3-1.7B-ContractNLI-CLINC-SIB-ONNX-genai-int4-S1S2
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- WebLLM / MLC LLM: https://github.com/mlc-ai/web-llm
- Librerías prebuilt MLC: https://github.com/mlc-ai/binary-mlc-llm-libs
- Paper Browser Immune System: https://arxiv.org/abs/2611.15302
- ContractNLI: https://stanfordnlp.github.io/contract-nli/
- CLINC150: https://github.com/clinc/oos-eval
- SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Proyecto Kev (receta de cabezas): https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
