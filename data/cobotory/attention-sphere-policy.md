# cobotory/attention-sphere-policy

## Resumen

Attention Sphere policy es una red neuronal pequeña de 5.744 parámetros desarrollada por cobotory que actúa como política de control para una pieza de arte generativo en navegador denominada Attention Sphere. El modelo no es un modelo de lenguaje: es un perceptrón multicapa (MLP) que recibe 48 entradas y produce 16 parámetros de efecto que modulan una nube de trazos que sigue al visitante y reacciona a datos externos como la actividad solar, los lanzamientos de cohetes o el ritmo de publicación de modelos de IA.

Su relevancia es de nicho: demuestra cómo una política entrenada por imitación de un profesor basado en reglas puede ejecutarse íntegramente en CPU con JavaScript plano, sin GPU ni dependencias, con un peso de solo 15,5 KB. Es un ejemplo de inferencia de borde (edge) extrema y de arte generativo reactivo a datos, no una herramienta de propósito general.

Arquitectura MLP de cuatro capas (48 → 64 → 32 → 16) con activación tanh, entrenada con 50.000 muestras y SGD con momento. Licencia CC BY 4.0 para los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP) denso, 48 → 64 → 32 → 16, activación tanh |
| Parámetros totales | 5.744 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantización | Punto flotante de media precisión (half precision), little-endian, base64 |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | CC BY 4.0 (pesos); código fuente Apache 2.0 |
| Formato de pesos | JSON (`policy-weights.json`) con estructura `{ format, version, sizes: [48, 64, 32, 16], layers: [{ w, b }] }`, disposición row-major `w[out][in]` |

## Arquitectura y entrenamiento

El modelo es un MLP de cuatro capas con 48 entradas, dos capas ocultas de 64 y 32 neuronas y 16 salidas, todas con activación tanh. Las 48 entradas se componen de 46 variables nombradas (actividad de erupciones solares, lanzamientos de cohetes, nuevos modelos de IA por hora, posición del Sol y la Luna, estación del año, cursor, voz y atención del visitante) más 2 entradas reservadas. Las 16 salidas codifican parámetros de efecto (rotación, ondulación, respiración, tono, saturación, brillo, destello, entre otros) que se decodifican en rangos de control.

El entrenamiento se realizó por imitación de un profesor legible basado en reglas, con 50.000 muestras generadas, SGD plano con momento y semilla 2027. El error absoluto medio frente al profesor es de 0,021, medido el 21 de diciembre de 2026. No hay RLHF, DPO ni datos de texto: el objetivo es aproximar la función del profesor con la mínima huella posible para ejecución en navegador.

## Capacidades

- Inferencia en CPU dentro del navegador con JavaScript plano, sin GPU ni dependencias.
- Mapeo determinista de 48 señales de entrada (datos astronómicos, de lanzamientos, de actividad de IA y de interacción del visitante) a 16 parámetros de efecto visual.
- Control reactivo en tiempo real de una visualización generativa (nube de trazos) que responde al cursor, la voz y la atención del usuario.
- Ejecución con huella de memoria mínima: pesos de 15,5 KB en media precisión.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni soporte multilingüe.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Arte generativo web reactivo: el modelo se integra en una página del navegador para modular en tiempo real la rotación, la ondulación y el color de una visualización de trazos según la posición del cursor y la voz del visitante, sin coste de GPU en el servidor.
- Instalaciones interactivas de bajo coste: al ejecutarse en CPU con 15,5 KB de pesos, puede desplegarse en kioscos, pantallas de museo o dispositivos embebidos con recursos limitados.
- Visualización de datos en directo: las entradas de actividad solar, lanzamientos de cohetes y modelos de IA por hora permiten construir paneles artísticos que reflejan el estado del mundo en tiempo real.
- Prototipado de políticas de control por imitación: sirve como ejemplo reproducible de destilación de un profesor basado en reglas a una red mínima, útil para enseñar o experimentar con imitation learning.
- Demostración educativa de inferencia en el borde: ilustra cómo un modelo entrenado puede portarse a JavaScript y ejecutarse en el cliente sin infraestructura de servidor.
- Personalización de experiencias web: al aceptar señales de atención y voz, puede adaptar la respuesta visual de una página a la interacción del usuario en tiempo real.
- Integración en visualizadores de datos científicos: los 46 inputs nombrados permiten mapear series temporales astronómicas o de industria a parámetros estéticos de forma consistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es el error absoluto medio frente al profesor basado en reglas: 0,021 (medido el 21 de diciembre de 2026).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU con soporte de JavaScript.
- Cabe en cualquier GPU de consumo y en cualquier dispositivo con navegador, incluidos móviles.
- Opciones de despliegue: JavaScript plano en navegador; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; al tratarse de un MLP de 5.744 parámetros, la inferencia es de microsegundos por llamada en CPU moderna.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables de la misma categoría (políticas MLP mínimas para arte generativo en navegador) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no programa y no procesa lenguaje natural.
- El dominio de aplicación está restringido a la visualización Attention Sphere; las salidas solo tienen sentido dentro de ese sistema.
- El rendimiento está acotado por la fidelidad al profesor basado en reglas (error absoluto medio de 0,021); no se ha evaluado su comportamiento fuera de la distribución de las 50.000 muestras de entrenamiento.
- Licencia CC BY 4.0 para los pesos: el uso comercial está permitido, pero exige atribución ("Attention Sphere by Cobotory"), enlace al repositorio, mención de la licencia e indicación de cambios en los pesos.
- El código fuente del repositorio está bajo Apache 2.0, con condiciones distintas a las de los pesos.
- No hay información sobre sesgos, idiomas ni evaluación de robustez; al no tratar texto ni datos personales, los riesgos habituales de los LLM no aplican, pero tampoco existe validación publicada.
- El modelo se creó y actualizó en diciembre de 2026; no hay historial de versiones ni mantenimiento documentado.

## Enlaces

- Hugging Face: https://huggingface.co/cobotory/attention-sphere-policy
- Repositorio fuente: https://github.com/cobotory/attention-sphere
- Página en vivo: https://cobotory.github.io/attention-sphere/
- Mirror en Hugging Face Spaces: https://huggingface.co/spaces/cobotory/attention-sphere
