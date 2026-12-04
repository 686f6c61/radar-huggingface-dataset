# AiArtifisens/michkat-tilawa-v1

## Resumen

Michkat Tilawa v1 es un modelo ONNX int8 de seguimiento de palabras para la memorización del Corán (hifz), desarrollado por AiArtifisens y autoalojado para el LMS Michkat Cloud (maher.michkat.app). No es un modelo de lenguaje generativo: es un componente especializado que, dada una recitación (tilawa) y una referencia textual, identifica la posición de la palabra recitada dentro del texto coránico para verificar la memorización del alumno.

El modelo se distribuye en formato ONNX cuantizado a int8 con la variante `spliced-clean-lite`, pensado para ejecución on-device (navegador o dispositivo del usuario), lo que reduce la latencia y evita enviar audio de recitación a servidores. Se acompaña del fichero `ref-v2.json` con la referencia textual empleada por el sistema de seguimiento.

La relevancia actual es acotada pero concreta: cubre un nicho de aplicaciones educativas religiosas donde se necesita reconocimiento de recitación coránica en tiempo real y en local. La información pública es muy escasa (repo de 0.0 GB, sin descargas ni likes, sin pipeline declarado), por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ONNX especializado en seguimiento de palabras; variante `spliced-clean-lite`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (única cuantización distribuida) |
| Idiomas soportados | árabe (ar) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8) + `ref-v2.json` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica únicamente que es un modelo de seguimiento de palabras para memorización coránica, distribuido como ONNX int8 con la variante `spliced-clean-lite` y acompañado del fichero de referencia `ref-v2.json`. No se especifican el número de parámetros, la familia arquitectónica (transformer, CNN, CTC, etc.), ni los detalles de la capa de salida.

Respecto al entrenamiento, la información pública no detalla el volumen de datos, la composición del corpus de recitaciones, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El autor indica que el modelo se construye sobre `@tilawa/core` (proyecto `yazinsai/tilawa`, con licencia MIT) y que el código de entrenamiento y replicación está en `zeddari/michkat-models`. Se trata, por tanto, de un modelo derivado y reempaquetado (white-labeled) para un producto concreto, no de un desarrollo desde cero documentado públicamente.

## Capacidades

- Seguimiento de palabras en recitación coránica: identifica la posición de la palabra recitada dentro del texto de referencia.
- Verificación de memorización (hifz): permite comprobar si el alumno recita la secuencia correcta.
- Ejecución on-device: el formato ONNX int8 está pensado para inferencia local, sin depender de servidores.
- Integración con LMS: diseñado para el sistema Michkat Cloud, con referencia textual en `ref-v2.json`.
- Idioma único: árabe.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking.

## Casos de uso

- Aplicación de memorización del Corán en navegador: el modelo ONNX int8 puede ejecutarse en el cliente y comparar la recitación del alumno con `ref-v2.json` para marcar la palabra actual en pantalla, sin enviar audio a un servidor.
- Seguimiento en tiempo real durante la recitación: al identificar la posición de cada palabra, permite resaltar el texto recitado y detectar saltos u omisiones en la secuencia.
- Evaluación automática de hifz en un LMS: integrado en Michkat Cloud, puede registrar el progreso del alumno por páginas o suras según las palabras correctamente seguidas.
- Modo offline en dispositivos de bajo recursos: al ser int8 y ONNX, es adecuado para tablets o móviles en entornos con conectividad limitada, habituales en escuelas coránicas.
- Herramienta de repaso autónomo: el alumno recita y el modelo verifica la posición de cada palabra, ofreciendo retroalimentación inmediata sin intervención del profesor.
- Integración en pipelines educativos propios: al tener licencia MIT y código de entrenamiento público, otros desarrolladores pueden adaptar el seguimiento a su propia interfaz o currículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del modelo no se indica; el repo figura como 0.0 GB).
- GPU recomendadas: no disponible. Al ser un modelo ONNX int8 orientado a on-device, es plausible su ejecución en CPU, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (formato nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de seguimiento de recitación coránica con datos públicos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Documentación muy escasa: sin número de parámetros, arquitectura ni datos de entrenamiento, la evaluación técnica independiente es limitada.
- Modelo de nicho: solo cubre árabe y la tarea de seguimiento de palabras en recitación coránica; no sirve para otras lenguas ni tareas generales.
- Repo de 0.0 GB: conviene verificar que los pesos estén realmente disponibles antes de integrarlo en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en la identificación de palabras.
- Dependencia de `ref-v2.json`: el comportamiento del sistema depende de la versión exacta del fichero de referencia; cambios en él pueden alterar los resultados.
- Riesgo de errores en recitaciones con ruido, dialectos o estilos de tilawa no representados en el entrenamiento (no documentado).
- Licencia MIT: permite uso comercial, pero se recomienda mantener la atribución a `@tilawa/core` y revisar las condiciones del proyecto original.
- Sin información sobre sesgos, alucinación o robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiArtifisens/michkat-tilawa-v1
- Código de entrenamiento y replicación: https://github.com/zeddari/michkat-models
- Proyecto base `@tilawa/core`: https://github.com/yazinsai/tilawa
- Michkat Cloud LMS: https://maher.michkat.app
