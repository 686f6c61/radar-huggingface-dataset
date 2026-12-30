# alexhegit/microduck-dance-pirouette180

## Resumen

`alexhegit/microduck-dance-pirouette180` es una política de control para robótica entrenada mediante aprendizaje por refuerzo (RL) y distribuida en formato ONNX. Forma parte del proyecto MicroDuck y está etiquetada como política (`microduck-policy`) especializada en la tarea de danza «pirouette180» sobre el robot HD1910 con firmware BAM. El repositorio tiene un tamaño de 0,0 GB, cero descargas y cero «likes», y se publicó el 27 de diciembre de 2026.

El modelo resuelve un problema muy acotado: generar acciones de control robótico a 50 Hz a partir de observaciones de dimensión 61, produciendo 14 acciones. La arquitectura interna de la red no está documentada en la model card; únicamente se especifica el contrato de entrada/salida (`obs[1,61] → actions[1,14]`), el periodo de control (50 Hz), un retardo de una unidad (`delay=1`), factor de escala 1.0, ausencia de filtro paso bajo e instrucción (comando) totalmente a cero.

Es relevante ahora por su carácter de ejemplo reproducible de política RL exportada a ONNX para despliegue en bucle de control en tiempo real, pero conviene advertir que el propio autor indica que este repositorio es un espejo: la copia mantenida se publica como `pirouette180-hd1910-unilab-v1` dentro de `alexhegit/microduck-policies`, con el mismo SHA-256. Este repositorio se conserva únicamente para entradas existentes de Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política RL exportada a ONNX; arquitectura interna no documentada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso, control a 50 Hz |
| Tipos de cuantizacion | No disponible (formato ONNX; no se documentan niveles de cuantización) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Datos adicionales del contrato de inferencia:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Entrada | `obs[1, 61]` |
| Salida | `actions[1, 14]` |
| Retardo (delay) | 1 |
| Escala | 1.0 |
| Filtro paso bajo | No (sin filtro) |
| Comando / instrucción | Todo a cero |
| Plataforma destino | Robot HD1910, firmware BAM |
| Librería declarada | `onnx` |
| Pipeline | `reinforcement-learning` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red (capas, tipo de transformer o MLP, número de parámetros). Lo único documentado es el contrato de inferencia: una política que consume un vector de observación de 61 elementos y emite 14 acciones a 50 Hz, con `delay=1`, escala 1.0, sin filtrado paso bajo y con el comando de instrucción fijado a cero. El sufijo «pirouette180» sugiere una tarea de giro de 180 grados, pero la model card no describe la recompensa ni la definición exacta de la tarea.

Tampoco se detallan los datos de entrenamiento (entorno de simulación, número de pasos, algoritmo RL, si hubo ajuste posterior como RLHF/DPO, que no aplicaría aquí). El tag `microduck-policy` y el nombre del espejo `pirouette180-hd1910-unilab-v1` apuntan a un entrenamiento en UniLab para el robot HD1910, pero esto es una inferencia a partir de la nomenclatura y no un dato confirmado en la información proporcionada.

## Capacidades

- Generación de acciones de control robótico a 50 Hz a partir de observaciones de 61 dimensiones.
- Ejecución de la tarea de danza «pirouette180» (giro de 180 grados) sobre el robot HD1910 con firmware BAM.
- Inferencia determinista bajo el contrato `obs[1,61] → actions[1,14]` con `delay=1` y escala 1.0.
- Exportación en ONNX, apta para ejecución en motores de inferencia ONNX Runtime.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni capacidades multilingües.
- No se documenta modo «thinking» ni ninguna otra capacidad especial.

## Casos de uso

- Control en bucle cerrado del robot HD1910 BAM: la política se consulta cada 20 ms (50 Hz) con la observación de 61 dimensiones y se aplican las 14 acciones resultantes; es su uso previsto y el único documentado.
- Reproducción de la tarea pirouette180 en simulación: cargar `policy.onnx` en ONNX Runtime y alimentarlo con observaciones del entorno UniLab para validar el comportamiento antes de desplegar en hardware.
- Integración en el arena de MicroDuck: el repositorio se mantiene específicamente para entradas existentes de Arena, por lo que sirve como referencia de política congelada con SHA-256 verificable.
- Verificación de integridad de pesos: al compartir SHA-256 con `pirouette180-hd1910-unilab-v1.onnx`, permite comprobar que una copia local coincide bit a bit con la versión mantenida.
- Base para experimentos de destilación o ajuste fino: al estar en ONNX y bajo Apache 2.0, puede usarse como punto de partida para entrenar variantes de la tarea o para comparar políticas en el mismo contrato de observación/acción.
- Benchmarking de motores de inferencia ONNX en robótica: el contrato fijo (61 → 14, 50 Hz) permite medir latencia y throughput de ONNX Runtime frente a otros backends en un caso realista de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de recompensa, tasa de éxito de la tarea, latencia ni throughput documentadas en la model card ni en los metadatos de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponibles. Por el tamaño aparente del artefacto, la inferencia probablemente sea viable en CPU, pero no está documentado.
- ¿Cabe en GPU de consumo? No disponible; no hay datos de memoria ni de arquitectura.
- Opciones de despliegue: ONNX Runtime (formato declarado `onnx`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput estimados: no disponibles. El único requisito temporal documentado es el periodo de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas RL para robots MicroDuck/HD1910). Como referencia interna del propio autor, existe la versión mantenida `pirouette180-hd1910-unilab-v1` en `alexhegit/microduck-policies`, que es la misma política (mismo SHA-256) y no un modelo distinto.

## Limitaciones y advertencias

- Repositorio espejo: el autor indica que la copia mantenida es `pirouette180-hd1910-unilab-v1` en `alexhegit/microduck-policies`; este repositorio no recibirá nuevas versiones y solo se conserva para entradas de Arena.
- Ámbito de aplicación muy restringido: la política está entrenada para la tarea pirouette180 en el robot HD1910 con firmware BAM y el contrato exacto `obs[1,61] → actions[1,14]`, 50 Hz, `delay=1`, escala 1.0, sin filtro paso bajo y comando a cero. Cualquier desviación de ese contrato invalida su comportamiento esperado.
- Sin información de arquitectura ni de entrenamiento: no se puede auditar la robustez, la generalización ni el dominio de fallo a partir de la model card.
- Sin datos de rendimiento: no hay métricas de éxito de la tarea, latencia ni estabilidad; no se recomienda su uso en producción sin validación previa en simulación y en hardware.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica como modelo de lenguaje, pero sí existe riesgo de acciones fuera de rango si las observaciones se salen de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Idiomas: no aplica; no es un modelo lingüístico.
- Descargas y «likes» a cero: no hay evidencia de uso externo ni de validación por la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-dance-pirouette180
- Repositorio de políticas mantenidas: https://huggingface.co/alexhegit/microduck-policies
- Versión mantenida (carpeta): https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/pirouette180-hd1910-unilab-v1
- ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/pirouette180-hd1910-unilab-v1/pirouette180-hd1910-unilab-v1.onnx
- Papers, blogs, repos de código y demos: no disponibles en la información proporcionada.
