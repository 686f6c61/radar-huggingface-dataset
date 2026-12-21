# dedsecapar/l41-model

## Resumen

l41-model es un modelo de clasificación de secuencias extremadamente pequeño publicado por el usuario dedsecapar en Hugging Face. Se trata de un BERT de una sola capa con inicialización aleatoria y dos etiquetas de salida, diseñado explícitamente como modelo de prueba ("benign test model") para validar el manejo de `auto_map` entre repositorios en el proceso `import_model` de Azure ML.

El modelo no ha sido entrenado para ninguna tarea real: sus pesos son aleatorios y su propósito es exclusivamente técnico, sirviendo como caso de prueba para flujos de importación de modelos con código personalizado alojado en un repositorio separado (`dedsecapar/l41-code`). El repositorio no contiene archivos `.py`; la referencia al código se realiza mediante `auto_map` en el `config.json`.

Por su naturaleza de prueba, no es un modelo utilizable en producción ni para tareas de clasificación reales, y no dispone de licencia, idiomas declarados ni pipeline especificados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) de 1 capa |
| Parametros totales | 990.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Sequence classification (2 etiquetas) |
| Codigo personalizado | `auto_map` apunta a `dedsecapar/l41-code` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura BERT estándar reducida a una única capa de encoder, con una cabeza de clasificación de secuencias que produce dos etiquetas. El número total de parámetros (990.594) es coherente con un transformer encoder mínimo, muy por debajo de los modelos BERT habituales (BERT-base tiene 110 millones de parámetros).

No ha habido entrenamiento: los pesos están inicializados de forma aleatoria, según indica la propia model card. No se dispone de información sobre datos de entrenamiento, tokenizador, composición del dataset ni técnicas de ajuste como RLHF o DPO. La única innovación técnica relevante es de tipo infraestructural: el modelo demuestra el uso de `auto_map` para referenciar código Python alojado en un repositorio canario público separado, sin incluir archivos `.py` en el propio repositorio del modelo.

## Capacidades

- Clasificación de secuencias con dos etiquetas de salida (capacidad nominal; los pesos son aleatorios y no producen predicciones significativas).
- Carga mediante `trust_remote_code` con resolución de `auto_map` hacia un repositorio externo.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües declaradas.
- No dispone de modo de razonamiento (thinking), audio ni otras capacidades especiales.

## Casos de uso

- Pruebas de importación de modelos en Azure ML: el modelo sirve para validar que el flujo `import_model` resuelve correctamente referencias `auto_map` entre repositorios, incluyendo repositorios de código separados del repositorio de pesos.
- Validación de pipelines de carga con `trust_remote_code`: permite comprobar que un entorno de ejecución descarga y ejecuta código remoto desde un repositorio canario sin incluir el código en el propio repositorio del modelo.
- Test de integración en CI/CD de plataformas de modelos: se puede usar como caso mínimo (menos de 1 millón de parámetros) para verificar que los sistemas de registro, descarga y serialización de modelos funcionan de extremo a extremo.
- Verificación de seguridad en sandboxes: al ser un modelo benigno sin llamadas de red ni credenciales, sirve para probar políticas de ejecución de código remoto en entornos aislados.
- Pruebas de compatibilidad de formatos: valida la carga de pesos en `safetensors` con una configuración mínima de BERT de una capa.
- Documentación y formación: puede emplearse como ejemplo didáctico de cómo estructurar un repositorio de modelo con `auto_map` y código externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión completa (menos de 1 millón de parámetros), por lo que cabe en cualquier GPU y también en CPU.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (incluso integradas) es suficiente.
- Cabe en cualquier GPU consumer, incluida una RTX 4090, y en GPUs integradas o CPU.
- Opciones de despliegue: carga directa con `transformers` usando `trust_remote_code=True`; no se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| l41-model | 990.594 | no disponible | Clasificacion (2 etiquetas) | no disponible | Hugging Face |
| BERT-tiny (prajjwal1/bert-tiny) | ~4,4 M | 512 | Encoder generico | Apache 2.0 | Hugging Face |
| DistilBERT-base | ~66 M | 512 | Encoder generico | Apache 2.0 | Hugging Face |

La comparativa es orientativa: l41-model no es un modelo entrenado, por lo que no es funcionalmente equivalente a los modelos de la tabla. No se dispone de alternativas directamente comparables en propósito (modelos canario de prueba para `auto_map`).

## Limitaciones y advertencias

- Los pesos son aleatorios: las predicciones no tienen significado y no deben usarse para ninguna tarea real.
- No se ha publicado licencia, lo que impide asumir permisos de uso comercial.
- No se declaran idiomas soportados ni longitud de contexto.
- El modelo requiere `trust_remote_code=True` y depende de un repositorio externo (`dedsecapar/l41-code`); si ese repositorio cambia o desaparece, la carga puede fallar.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento en producción, ya que no es un modelo entrenado.
- La model card indica que no hay credenciales, llamadas de red externas ni exfiltración, pero se recomienda auditar el repositorio de código remoto antes de ejecutarlo en entornos sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/dedsecapar/l41-model
- Repositorio de codigo referenciado (auto_map): https://huggingface.co/dedsecapar/l41-code
