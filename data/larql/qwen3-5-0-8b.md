# larql/qwen3.5-0.8b

## Resumen

`larql/qwen3.5-0.8b` es un contenedor VINDEX3 publicado por el autor `larql` que empaqueta los pesos originales del modelo `Qwen/Qwen3.5-0.8B` de Qwen sin modificarlos, junto con la estructura del modelo como grafo ejecutable e inspeccionable. No es un fine-tune ni una destilacion: es una recodificacion del modelo base en un formato específico para el runtime LARQL (requiere v0.8.0 o superior).

El modelo subyacente es Qwen3.5 en su variante de 0,8B parámetros, con una arquitectura híbrida que combina capas de atención con capas Gated DeltaNet. La utilidad de este repositorio concreto es permitir la ejecución en CPU, la captura de trazas mediante LQL y la aplicacion de intervenciones sobre la activacion del modelo, lo que lo orienta a investigacion de interpretabilidad y depuracion de inferencia más que a despliegue en produccion.

El repositorio tiene un tamano de 1,7 GB y se distribuye bajo Apache 2.0. En la informacion disponible figura con 0 descargas y 0 likes, y con fecha de creacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas de atención + capas Gated DeltaNet (modelo base Qwen3.5) |
| Parametros totales | Aproximadamente 0,8B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el contenedor incluye pesos BF16 y BF16+F32 sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor VINDEX3 (pesos BF16 y BF16+F32) |

## Arquitectura y entrenamiento

El modelo base, Qwen3.5-0.8B, combina capas de atención clasica con capas Gated DeltaNet. Segun la model card del contenedor, las capas Gated DeltaNet carecen de cabezas de atención, por lo que las sentencias de cabecera en LQL solo operan sobre las capas de atención. No se detallan en la informacion disponible el numero de capas, dimensiones ocultas ni el numero de tokens de entrenamiento.

El repositorio no aporta un entrenamiento propio: se indica explicitamente que los pesos BF16 y BF16+F32 se reempaquetan sin modificar a partir de `Qwen/Qwen3.5-0.8B@2fc06364715b967f1860aea9cf38778875588b17`. La innovacion tecnica del contenedor es la exposicion de la estructura del modelo como grafo ejecutable e inspeccionable, con verificación y digests documentados en `PROVENANCE.md`. El modelo esta ajustado para chat y el runtime `larql` aplica su plantilla de chat.

## Capacidades

- Generacion de texto en CPU mediante `larql run` y modo conversacional con `larql chat`.
- Captura de trazas y aplicacion de intervenciones mediante LQL.
- Inspeccion estructural del grafo del modelo y de las capas de atención.
- Plantilla de chat aplicada automaticamente por el runtime.
- No soportado en LARQL v0.8.0: backend Metal, parcheo de aristas (`WITH EDGE`) e entrada de imagenes.
- No se dispone de informacion sobre soporte de tool calling, razonamiento multi-paso, matemáticas o capacidades multilingues.

## Casos de uso

- Investigacion de interpretabilidad: el contenedor permite capturar activaciones con LQL y aplicar intervenciones sobre capas concretas para estudiar el comportamiento interno del modelo.
- Analisis de capas híbridas: al exponer la estructura como grafo, se pueden comparar el comportamiento de las capas de atención frente a las capas Gated DeltaNet.
- Ejecucion local sin GPU: el runtime soporta generacion de texto e intervenciones en CPU, adecuado para entornos sin acelerador.
- Prototipado de chat en local: `larql chat` aplica la plantilla de chat del modelo, lo que facilita pruebas conversacionales rapidas.
- Verificacion de procedencia y cadena de custodia de pesos: `PROVENANCE.md` documenta digests, util en auditoria de artefactos.
- Educacion y experimentacion con el formato VINDEX3: el repositorio sirve de ejemplo de como recodificar un modelo de 0,8B en un contenedor inspeccionable.
- Reproduccion de inferencia con pesos sin modificar: al conservar BF16 y BF16+F32 originales, se puede auditar que los resultados corresponden al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU soportada por el runtime LARQL v0.8.0 o superior; no se requiere GPU.
- VRAM estimada: no disponible. El repositorio ocupa 1,7 GB con pesos BF16 y BF16+F32.
- GPU recomendadas: no disponible; el backend Metal no esta soportado en v0.8.0 y se rechaza con un motivo explicito.
- Cabe en GPU de consumo: no disponible (el soporte documentado es CPU).
- Opciones de despliegue: LARQL (instalacion mediante `larql run hf://larql/qwen3.5-0.8b`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `larql/qwen3.5-0.8b` | ~0,8B | No disponible | Apache 2.0 | VINDEX3 (BF16/BF16+F32) | Contenedor para LARQL; ejecucion CPU; grafo inspeccionable |
| `Qwen/Qwen3.5-0.8B` | ~0,8B | No disponible | Apache 2.0 | Pesos del modelo base (formato no especificado aqui) | Modelo original; no incluye grafo inspeccionable ni intervenciones LQL |
| Otros modelos de ~0,8B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Requiere LARQL v0.8.0 o superior; versiones anteriores no pueden cargar el contenedor.
- No soportado en v0.8.0: backend Metal, parcheo de aristas (`WITH EDGE`) y entrada de imagenes.
- Las capas Gated DeltaNet no tienen cabezas de atención, por lo que las sentencias de cabecera en LQL solo funcionan sobre las capas de atención.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto efectiva en la informacion disponible.
- Licencia Apache 2.0 en el modelo base y en el contenedor; conviene revisar los terminos del proyecto Qwen y del runtime LARQL para uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay senales de adopcion ni de validacion comunitaria.
- Al ser un reempaquetado sin modificar de los pesos, cualquier limitacion del modelo base Qwen3.5-0.8B se hereda integramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/larql/qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Formato VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Procedencia y digests: https://huggingface.co/larql/qwen3.5-0.8b/blob/main/PROVENANCE.md
