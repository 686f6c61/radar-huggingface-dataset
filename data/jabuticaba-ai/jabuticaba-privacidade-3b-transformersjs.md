# jabuticaba-ai/jabuticaba-privacidade-3b-transformersjs

## Resumen

Jabuticaba Privacy 3B (Transformers.js layout) es un modelo especializado en clasificación y decisión sobre políticas de privacidad, desarrollado por jabuticaba-ai a partir de SmolLM3-3B de Hugging Face. No es un modelo generativo de propósito general, sino un sistema de dos niveles (system-1 y system-2) que combina una cabeza de decisión tipada con generación de lenguaje sobre los mismos pesos, orientado a evaluar el cumplimiento de RGPD y LGPD en textos de privacidad.

El modelo se distribuye en formato ONNX cuantizado a int4, empaquetado para el ecosistema Transformers.js, lo que permite ejecutarlo en el navegador tanto vía WebGPU como en CPU mediante WASM. Esto lo hace relevante para aplicaciones que necesitan analizar políticas de privacidad localmente, sin enviar datos a servidores externos, con latencias medidas de 0,45 s por decisión en WebGPU y 6,8 s en CPU WASM sobre un Apple M2 Pro.

La arquitectura parte de SmolLM3-3B (3.000 millones de parámetros, transformer denso) y añade cabezas de decisión separadas que se aplican sobre los estados ocultos. La licencia es GPL-3.0, condicionada por los datos de entrenamiento GDPR-Transparency-200, lo que limita su uso en productos propietarios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base SmolLM3-3B) con cabezas de decisión tipadas (system-1 / system-2) |
| Parámetros totales | 3.000 millones (modelo base SmolLM3-3B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | int4 (ONNX q4); el repo incluye `onnx/model_q4.onnx` |
| Idiomas soportados | Inglés (en), portugués (pt) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (int4), con cabezas en `heads/` y manifiestos JSON; incluye `chat_template.jinja` |
| Tamaño del repo | 1,8 GB |
| Librería | s1s2 (también compatible con Transformers.js) |
| Modelo base | HuggingFaceTB/SmolLM3-3B (Apache-2.0) |

## Arquitectura y entrenamiento

El modelo se construye sobre SmolLM3-3B, un transformer denso de 3.000 millones de parámetros. Sobre él se añaden cabezas de decisión separadas que operan sobre los estados ocultos en posiciones de lectura específicas, siguiendo el patrón system-1 (decisión rápida en un solo paso) y system-2 (generación explicativa con los mismos pesos). Las cabezas se entrenaron con un recetario derivado de Kev (Apache-2.0) y la idea del margen de confianza proviene de CT0 de Alias Robotics.

Los datos de entrenamiento incluyen el corpus GDPR-Transparency-200 (GPL-3.0, de tomcory/privacy-policy-annotator, solo ids y scripts, sin texto de políticas redistribuido), el corpus Claudinha para LGPD (CC BY 4.0, Zenodo 13371639) y datos sintéticos Kev (legacy_policy y compositional, Apache-2.0). No se especifica el número total de tokens ni si hubo RLHF o DPO. La innovación técnica principal es la decisión tipada con opciones restringidas y un margen de confianza que permite derivar a un modo generativo cuando la certeza es baja.

## Capacidades

- Clasificación y decisión sobre textos de privacidad: responde preguntas de opción múltiple (por ejemplo, si un pasaje aborda los destinatarios de los datos) con una opción, confianza y margen.
- Decisión tipada (typed decisions): las preguntas se definen en el manifiesto con tipo `choice` y opciones restringidas, lo que limita la salida a valores predefinidos.
- Generación de lenguaje explicativa: el mismo modelo puede generar una justificación textual de la decisión mediante `generate`, útil cuando el margen es bajo.
- Modo dual system-1 / system-2: decisión rápida en un paso y explicación generativa bajo demanda.
- Ejecución en navegador: compatible con Transformers.js, WebGPU y CPU WASM.
- Multilingüe limitado: inglés y portugués.
- Soporte de manifiestos por tarea e idioma (`manifest.json`, `manifest.pt.json`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso general.

## Casos de uso

- Análisis local de políticas de privacidad en el navegador: una aplicación web puede cargar el modelo vía Transformers.js y evaluar si una política cumple requisitos de transparencia del RGPD sin enviar el texto a un servidor, gracias a la ejecución en WebGPU o WASM.
- Auditoría de cumplimiento LGPD en portugués: usando `manifest.pt.json`, un equipo legal o de compliance puede clasificar pasajes de políticas brasileñas y obtener decisiones tipadas con confianza y margen.
- Triaje automatizado con revisión humana: cuando el margen de decisión es inferior a un umbral (por ejemplo, 0,2), el sistema deriva a revisión y genera una explicación con `generate`, lo que encaja en flujos de revisión por excepción.
- Herramientas de privacidad para desarrolladores: integración en extensiones o paneles que señalan cláusulas problemáticas sobre destinatarios de datos, con latencias de 0,45 s por decisión en WebGPU.
- Prototipado de clasificadores de políticas en investigación: el par decisión/explicación permite estudiar la calibración del margen y comparar el modo system-1 frente al system-2 sobre los mismos pesos.
- Despliegue edge sin GPU dedicada: la variante WASM permite ejecutar el modelo en portátiles convencionales con un pico de pestaña de 4,0 GB durante la carga, adecuado para demos y entornos sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta mediciones de paridad y latencia:

| Medición | Entorno | Resultado |
|---|---|---|
| Paridad de estados ocultos con el build GenAI | Node CPU (onnxruntime-node 1.30.0, transformers.js 4.3.1), 20 prompts | Diferencia máxima 0 |
| Paridad de probabilidades de cabeza | Node CPU, 20 prompts | Diferencia máxima 0 |
| Paridad de decisiones | Node CPU, 20 prompts | 20/20 iguales |
| Paridad de decisiones | Chrome 157 WebGPU (Apple M2 Pro), 20 prompts | 20/20 iguales al build GenAI |
| Latencia por decisión | Chrome 157 WebGPU (Apple M2 Pro) | 0,45 s; memoria de página 0,5 GB |
| Latencia por decisión | Chrome 157 CPU WASM (Apple M2 Pro) | 6,8 s; memoria de página 2,8 GB (pico 4,0 GB al cargar) |
| Ejemplo de decisión | Node CPU | Yes, confianza 0,97, margen 0,94 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 1,8 GB en int4; en WebGPU la memoria de página medida es de 0,5 GB (sin contar búferes de GPU).
- GPU recomendadas: no se especifican modelos concretos; las pruebas se hicieron en un Apple M2 Pro con WebGPU. Para servidores, una GPU con soporte WebGPU o suficiente memoria para 3B en int4 (aproximadamente 2 GB) es suficiente.
- Cabe en GPU de consumo: sí, por tamaño (3B en int4), aunque no se documentan pruebas en RTX 4090 u otras tarjetas discretas.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), librería s1s2 (`@s1s2/web`), ONNX Runtime; el pipeline `decision` requiere el PR #1943 de transformers.js (borrador).
- Latencia y throughput: 0,45 s por decisión en WebGPU y 6,8 s en CPU WASM sobre Apple M2 Pro; no se reporta throughput agregado.
- En CPU WASM el pico de memoria de pestaña es de 4,0 GB durante la carga, lo que puede ser limitante en dispositivos con poca RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jabuticaba Privacy 3B (Transformers.js) | 3B | No disponible | Clasificación de privacidad con cabezas de decisión, int4 ONNX | GPL-3.0 | Hugging Face, Transformers.js |
| jabuticaba-privacidade-3b (build de referencia) | 3B | No disponible | Mismo especialista en formato ONNX Runtime GenAI | GPL-3.0 | Hugging Face |
| SmolLM3-3B (base) | 3B | No disponible | Generación de texto general | Apache-2.0 | Hugging Face |
| eduardoworrel/SmolLM3-3B-GDPR-LGPD-ONNX-transformersjs-S1S2 | 3B | No disponible | Publicación equivalente del mismo especialista | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia GPL-3.0: impide su uso en productos propietarios sin liberar el código; viene condicionada por los datos GDPR-Transparency-200.
- Las cabezas de decisión son archivos separados en `heads/` y Transformers.js por sí solo no las lee; se requiere s1s2 o el PR #1943.
- El grafo ONNX tiene modificaciones respecto al build GenAI: dimensión de cabeza del KV cache fijada, lectura de filas de la tabla int4 con operaciones ONNX estándar (sin GatherBlockQuantized, por falta de kernel en CPU de navegador) y `lm_head` dividido en 4 partes para caber en memoria wasm32.
- Solo inglés y portugués; no se documenta cobertura de otros idiomas.
- El margen de confianza bajo no equivale a error: el umbral de 0,2 es un ejemplo y debe calibrarse por caso.
- Riesgo de alucinación en el modo generativo (`generate`), que no está validado como clasificador.
- La paridad medida se basa en 20 prompts escritos para la comprobación, no en un conjunto de test independiente.
- El rendimiento en CPU WASM (6,8 s por decisión) y el pico de 4,0 GB de memoria pueden ser limitantes en producción.
- No hay datos publicados sobre sesgos, contexto máximo ni comportamiento fuera del dominio de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-3b-transformersjs
- Build de referencia (ONNX Runtime GenAI): https://huggingface.co/jabuticaba-ai/jabuticaba-privacidade-3b
- Publicación equivalente: https://huggingface.co/eduardoworrel/SmolLM3-3B-GDPR-LGPD-ONNX-transformersjs-S1S2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Repositorio s1s2: https://github.com/eduardoworrel/s1s2
- Código de decisión (referencia): https://github.com/eduardoworrel/s1s2/blob/1ecbd80d380a78d43056fa10e0c95745261194a5/src/decide.ts#L85-L139
- PR de transformers.js para pipeline decision: https://github.com/huggingface/transformers.js/pull/1943
- Datos GDPR-Transparency-200: https://github.com/tomcory/privacy-policy-annotator
- Corpus Claudinha (LGPD): https://zenodo.org/records/13371639
- Recetario Kev: https://github.com/jaredpalmer/kev
- Precursor alias3-web: https://huggingface.co/aliasrobotics/alias3-web
- Paper referenciado: arXiv:2611.15302
