# marcela-ai/bert-es-intenciones

## Resumen

`marcela-ai/bert-es-intenciones` es un repositorio de Hugging Face que se presenta como una propuesta de clasificación de intenciones en español, construida sobre el modelo base `dccuchile/bert-base-spanish-wwm-cased`. Sin embargo, la propia model card aclara de forma explícita que se trata de un *fixture* sintético y ficticio: no se ha entrenado ni publicado ningún modelo derivado, y el repositorio no incluye pesos ajustados (*fine-tuned*). Por tanto, no existe un artefacto desplegable asociado a este identificador.

El único modelo real implicado es el *upstream* `dccuchile/bert-base-spanish-wwm-cased`, un BERT base en español con *whole word masking* y *cased* desarrollado por el grupo DCC de la Universidad de Chile. Ese modelo sí es un transformer encoder de arquitectura BERT, con aproximadamente 110 millones de parámetros y una longitud de contexto típica de 512 tokens, pensado para tareas de comprensión del lenguaje (clasificación, NER, QA extractiva) y no para generación.

La relevancia de esta ficha es fundamentalmente práctica: sirve para documentar que el repositorio `marcela-ai/bert-es-intenciones` no debe evaluarse como un modelo de clasificación de intenciones listo para producción, sino como un contenedor de metadatos que apunta a un modelo base ajeno. Cualquier evaluación técnica debe hacerse sobre el modelo de `dccuchile`, respetando su licencia y condiciones de acceso originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) del modelo base; el repositorio no aporta arquitectura propia |
| Parametros totales | No disponible en la informacion proporcionada (el base BERT es de ~110 M, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no incluye pesos ajustados) |

## Arquitectura y entrenamiento

El repositorio declara como `base_model` a `dccuchile/bert-base-spanish-wwm-cased`, un BERT de tipo encoder. La model card indica de forma literal que se trata de un *fixture* de repositorio ficticio y que no se entrenó ni publicó ningún modelo derivado. No consta información sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre técnicas de ajuste como RLHF o DPO, porque no existe un proceso de ajuste documentado para este identificador.

Tampoco se describe ninguna innovación técnica propia: no hay decodificación especulativa, atención lineal ni modificaciones arquitectónicas. La única referencia técnica válida es la del modelo *upstream*, cuyas características (whole word masking, tokenización cased, corpus en español) deben consultarse en su propia model card.

## Capacidades

- No se puede atribuir ninguna capacidad funcional al repositorio `marcela-ai/bert-es-intenciones`, ya que no contiene pesos ajustados.
- La finalidad declarada (clasificación de intenciones en español) es una propuesta, no una capacidad implementada.
- No hay evidencia de soporte de *tool calling* ni de *function calling*.
- No hay evidencia de soporte de agentes ni de razonamiento multi-paso.
- No hay información sobre capacidades multilingües verificadas.
- No hay capacidades especiales documentadas (modo *thinking*, visión, audio, etc.).
- Cualquier capacidad real debería evaluarse sobre el modelo base `dccuchile/bert-base-spanish-wwm-cased`, que es un encoder orientado a comprensión del lenguaje.

## Casos de uso

- Auditoría de repositorios de Hugging Face: usar este identificador como ejemplo de *fixture* sintético para probar pipelines de catalogación que detecten repositorios sin pesos y con `base_model` apuntando a terceros.
- Validación de metadatos en herramientas internas: comprobar que un sistema de inventario marca correctamente este repositorio como "sin artefacto desplegable" y lo enlaza con el modelo *upstream*.
- Formación de equipos: emplearlo como caso didáctico sobre por qué no debe asumirse que un repositorio con nombre descriptivo contiene un modelo entrenado.
- Pruebas de gobernanza de licencias: verificar que el pipeline de compliance bloquea el uso comercial de un repositorio cuya licencia figura como "no disponible" y que redirige la revisión al modelo base original.
- Detección de duplicados y cadenas de derivación: analizar cómo se resuelve la relación `base_model` / `base_model:finetune` cuando el repositorio derivado es ficticio.
- Documentación de referencia: citar esta ficha en guías internas que expliquen la diferencia entre un *checkpoint* real y un contenedor de propuesta.
- Para clasificación de intenciones real en español, el caso de uso aplicable sería sobre `dccuchile/bert-base-spanish-wwm-cased` ajustado con un dataset propio, no sobre este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este repositorio, al no contener pesos.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible para este identificador.
- Latencia y throughput estimados: no disponible.
- Cualquier estimación de hardware debería realizarse sobre el modelo base `dccuchile/bert-base-spanish-wwm-cased`, previa verificación de sus propios requisitos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marcela-ai/bert-es-intenciones | No disponible (sin pesos) | No disponible | No disponible | No disponible | Repositorio sin artefacto |
| dccuchile/bert-base-spanish-wwm-cased | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | Modelo base real publicado |
| Alternativas de clasificacion de intenciones en espanol | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- El repositorio es un *fixture* sintético y ficticio: no contiene pesos ajustados ni un modelo entrenado.
- La licencia figura como "no disponible", lo que impide determinar condiciones de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación o limitaciones de contexto e idioma, porque no existe un modelo evaluable.
- No debe citarse como un clasificador de intenciones en producción: la propia model card lo desmiente.
- Cualquier uso real debe remitirse al modelo *upstream* `dccuchile/bert-base-spanish-wwm-cased`, revisando su licencia y condiciones de acceso originales.
- El identificador puede inducir a error en catálogos automatizados que no verifiquen la presencia de pesos.
- No se recomienda integrarlo en pipelines de evaluación de modelos sin una comprobación previa de artefactos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/marcela-ai/bert-es-intenciones
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Ficheros del modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased/tree/main
