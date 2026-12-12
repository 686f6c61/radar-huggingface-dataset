# AndrPixel/Ministral-3-3B-Instruct-2512-GGUF-mirror

## Resumen

Ministral-3-3B-Instruct-2512 es un modelo de lenguaje de 3.429.006.336 parámetros (aproximadamente 3,4 mil millones) desarrollado por Mistral AI, distribuido bajo licencia Apache 2.0. Esta ficha documenta un espejo no oficial (`AndrPixel/Ministral-3-3B-Instruct-2512-GGUF-mirror`) que contiene una copia byte a byte del fichero cuantizado `Ministral-3-3B-Instruct-2512-Q4_K_M.gguf` del repositorio oficial `mistralai/Ministral-3-3B-Instruct-2512-GGUF`, en la revisión `eb599d408350ea2bb60452cb86be7c7b2fc28227`, con SHA-256 `9ed150d4367e68df0ac8e1540f6ddc65b42d0ee26378329d1ecbca60f93fc5f8`.

El modelo pertenece a la familia Ministral de Mistral AI, orientada a despliegues ligeros en el borde (edge) y en entornos con recursos limitados, y está ajustado para instrucciones (variante Instruct) con capacidad conversacional. El espejo tiene como finalidad declarada el testeo de una aplicación de servidor de IA autoalojado, no una publicación oficial del desarrollador.

Por su tamaño (3,4 B de parámetros) y su cuantización Q4_K_M, resulta relevante para inferencia en GPUs de consumo y en CPU, con un peso en disco de aproximadamente 2,1 GB en el repositorio. No se dispone de información detallada sobre arquitectura interna, datos de entrenamiento ni benchmarks en la información proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: mistralai/Ministral-3-3B-Instruct-2512-GGUF) |
| Parametros totales | 3.429.006.336 (~3,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero incluido en el espejo); no disponible el resto de variantes |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors como dato de parametros del modelo base) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible la arquitectura concreta del modelo (tipo de transformer, atención, mecanismos híbridos, etc.). El identificador de la familia (Ministral) y la variante Instruct indican un modelo ajustado para seguir instrucciones y mantener conversaciones, pero no se detalla el proceso de alineación (RLHF, DPO u otros) ni el volumen o composición de los datos de entrenamiento.

El único dato técnico verificable es el del artefacto distribuido: una cuantización Q4_K_M en formato GGUF, copiada sin modificaciones del repositorio oficial de Mistral AI en la revisión indicada, con verificación de integridad mediante SHA-256. Cualquier innovación técnica del modelo (decodificación especulativa, atención lineal, etc.) debe consultarse en la model card del repositorio oficial, no en este espejo.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones (variante Instruct).
- Uso en pipelines de chat multi-turno, según la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere integración con infraestructuras de inferencia tipo API.
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible (los idiomas no están declarados en el repositorio).

## Casos de uso

- Asistente conversacional autoalojado: el modelo, en su cuantización Q4_K_M de ~2,1 GB, puede desplegarse en un servidor modesto o en local para gestionar conversaciones de chat sin depender de servicios externos.
- Pruebas de integración de servidores de IA: el espejo se publicó expresamente para testear la aplicación "Мой сервер с ИИ", por lo que encaja en entornos de validación de infraestructura de inferencia.
- Prototipado rápido en GPUs de consumo: su tamaño reducido permite iterar sobre prompts y flujos conversacionales en hardware asequible antes de escalar a modelos mayores.
- Generación de texto en el borde (edge): adecuado para dispositivos con recursos limitados donde no es viable un modelo de decenas de miles de millones de parámetros.
- Filtrado y clasificación de texto ligera: tareas de resumen, reescritura o etiquetado que no requieran razonamiento complejo y se beneficien de baja latencia.
- Evaluación comparativa de cuantizaciones: al ser una copia verificada de un fichero oficial, sirve para reproducir experimentos de calidad frente a otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para la cuantización Q4_K_M incluida (peso del fichero); el consumo real depende de la ventana de contexto y del backend.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabe en GPUs de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con al menos 4 GB de VRAM (por ejemplo, gamas RTX xx60 y superiores); dato no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama (compatibles con GGUF); otras opciones (vLLM, TGI) no están confirmadas para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del modelo y titular de derechos es Mistral AI; debe consultarse el repositorio original para autoría, condiciones y soporte.
- Solo se distribuye una cuantización (Q4_K_M); no hay otras variantes en este repositorio.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe no está garantizado.
- No se dispone de información sobre sesgos, tasa de alucinación ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar el fichero LICENSE del repositorio original en la revisión citada.
- Riesgo de reproducibilidad: al ser una copia de una revisión concreta, cambios posteriores en el repositorio oficial no se reflejarán aquí.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/Ministral-3-3B-Instruct-2512-GGUF-mirror
- Repositorio oficial (modelo base): https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-GGUF
- Revisión del modelo base citada: `eb599d408350ea2bb60452cb86be7c7b2fc28227`
