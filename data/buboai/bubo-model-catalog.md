# BuboAI/bubo-model-catalog

## Resumen

BuboAI/bubo-model-catalog no es un modelo de lenguaje, sino un manifiesto JSON ligero (`catalog_v1.json`) publicado bajo licencia Apache 2.0 en el repositorio de Hugging Face de BuboAI. Lo consume la aplicación **Bubo** en iOS, a través del componente `BuboModelCatalogUpdateManager`, para aplicar actualizaciones OTA sin necesidad de recompilar ni publicar una nueva versión en la App Store.

El fichero define el catálogo curado de modelos y LoRA disponibles en la app: notas de versión localizadas de una línea, pinning opcional de revisiones concretas y redirección retrocompatible de repositorios condicionada por `min_app_version`. Cuando el dispositivo está sin conexión o el recurso no es accesible, Bubo recurre al 100 % a sus valores por defecto compilados y a comprobaciones directas de commit-SHA en Hugging Face.

Es relevante porque ejemplifica un patrón de distribución de modelos en aplicaciones móviles: separar la configuración del catálogo del binario de la app para actualizar modelos, cuantizaciones o LoRA sin pasar por revisión de tienda. El repositorio no contiene pesos ni arquitectura de red neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene un manifiesto JSON, no un modelo neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el manifiesto puede incluir notas de versión localizadas, sin idiomas declarados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica: el artefacto es un fichero JSON (`catalog_v1.json`) |

Metadatos del repositorio:

| Campo | Valor |
|---|---|
| ID | BuboAI/bubo-model-catalog |
| Autor | BuboAI |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | No disponible |
| Creado | 2026-12-24T08:03:51.000Z |
| Actualizado | 2026-12-24T08:03:52.000Z |
| Región | us |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no hay arquitectura de red, tokens de entrenamiento, dataset ni fases de RLHF o DPO. Técnicamente es un documento JSON versionado (`catalog_v1.json`) con una estructura de catálogo consumida por el cliente iOS.

Los mecanismos descritos en la model card son: actualización OTA sin recompilar (`BuboModelCatalogUpdateManager`), notas de versión localizadas de una línea, fijado opcional de revisiones (`revision pinning`) y repuntado retrocompatible de repositorios sujeto a `min_app_version`. Como salvaguarda, ante fallos de red o recursos inaccesibles el cliente recurre a los valores por defecto compilados en la app y a la verificación directa de commit-SHA en Hugging Face.

## Capacidades

- Describir a la app Bubo el catálogo curado de modelos y LoRA disponibles.
- Permitir actualizaciones OTA del catálogo sin recompilar el binario ni publicar versión nueva.
- Ofrecer notas de versión localizadas de una línea.
- Fijar revisiones concretas de repositorio de forma opcional.
- Redirigir repositorios de forma retrocompatible, con control de versión mínima de app (`min_app_version`).
- Mantener degradación segura en modo offline usando los valores compilados por defecto y comprobaciones de commit-SHA contra Hugging Face.
- No incluye inferencia, tool calling, agentes ni capacidades multilingües propias: esas funciones residen en los modelos referenciados por el catálogo, no en este repositorio.

## Casos de uso

- Actualizaciones OTA de catálogo en Bubo (iOS): el fichero permite añadir o retirar modelos y LoRA referenciados por la app sin recompilar ni pasar de nuevo por revisión de la App Store, porque el cliente lo descarga y lo aplica en tiempo de ejecución.
- Fijado de revisiones para reproducibilidad: `revision pinning` permite bloquear un commit concreto de un repositorio de Hugging Face para evitar que un cambio inesperado aguas arriba rompa la app, asegurando builds reproducibles.
- Compatibilidad hacia atrás en versiones antiguas de la app: el gate `min_app_version` permite redirigir repositorios solo a clientes lo bastante nuevos, de modo que los usuarios con versiones antiguas siguen apuntando a los modelos anteriores sin romperse.
- Notas de versión localizadas: el catálogo transporta textos de release de una línea por idioma, de modo que la interfaz puede informar del cambio de modelo sin necesidad de traer cadenas en una nueva compilación.
- Despliegue con degradación offline: si el dispositivo no tiene red, Bubo sigue funcionando porque el catálogo compilado y las comprobaciones de commit-SHA directamente contra Hugging Face cubren el caso de fallo del manifiesto.
- Auditoría y diagnóstico de modelos empaquetados: al concentrar referencias de modelo, revisión y compatibilidad en un solo JSON versionado, es posible revisar en un único artefacto qué modelos expone la app en cada versión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Al no ser un modelo de lenguaje, no aplican métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el artefacto es un JSON que se descarga y se parsea en el cliente.
- GPU recomendadas: no aplica; la carga recae en los modelos referenciados por el catálogo, cuyos requisitos dependen de cada entrada del manifiesto.
- Consumo en dispositivo: el repositorio no publica tamaño del fichero ni coste de memoria; al tratarse de un manifiesto «lightweight», se espera un coste despreciable de descarga y parseo en iOS, sin cifras confirmadas.
- Opciones de despliegue: el consumo es mediante `BuboModelCatalogUpdateManager` en la app iOS; no aplican vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles para el catálogo; dependen de los modelos referenciados.

## Comparativa con modelos similares

No disponible. La categoría es un manifiesto de catálogo OTA para una app móvil y no hay alternativas identificadas en la información proporcionada.

| Criterio | BuboAI/bubo-model-catalog | Alternativas |
|---|---|---|
| Tipo | Manifiesto JSON de catálogo | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Descargas | 0 | No disponible |
| Pipeline | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: no debe utilizarse para inferencia ni evaluarse con benchmarks de LLM.
- Licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución y conservación de avisos, pero conviene verificar también las licencias de los modelos y LoRA que el catálogo referencia, que son independientes de esta.
- El esquema exacto de `catalog_v1.json` no está documentado en la información disponible; su consumo depende de la versión del cliente iOS de Bubo, y los campos podrían cambiar entre versiones de esquema.
- Riesgo de ruptura si la app cambia el contrato del manifiesto: la compatibilidad está gestionada con `min_app_version`, pero no se documentan garantías formales de esquema ni validación de integridad (firma criptográfica) del catálogo.
- El catálogo se creó y actualizó el 2026-12-24 con 0 descargas y 0 likes: no hay evidencia pública de uso ni historial de mantenimiento.
- No declara idiomas soportados en la metadata; las notas de versión localizadas son una función del cliente, no una capacidad verificada del repositorio.
- Las comprobaciones directas de commit-SHA contra Hugging Face y los valores compilados por defecto son la red de seguridad; si esos commits aguas arriba se eliminan o cambian de visibilidad, el cliente podría perder el modelo referenciado.
- No se detallan sesgos, riesgo de alucinación ni limitaciones de contexto porque no hay modelo generativo en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BuboAI/bubo-model-catalog
- Artifact referenciado en la model card: `catalog_v1.json`
- Otros enlaces (papers, blogs, demos, repositorios de código): no disponibles en la información proporcionada.
