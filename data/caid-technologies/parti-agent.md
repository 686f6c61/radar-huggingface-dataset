# caid-technologies/parti-agent

## Resumen

Parti Agent es un componente de la familia Parti de Caid Technologies, orientado a la planificación de construcciones de hardware. Su función concreta es actuar como validador y reparador de planes de montaje generados por otros modelos de la familia: recibe un blueprint (lista de piezas, requisitos y pasos de ensamblaje) y comprueba que las referencias entre piezas, el orden de los pasos y los totales de suministro son coherentes. Cuando una regla detecta un problema, el modelo puede revisar las secciones afectadas y volver a pasar la comprobación completa.

La ficha pública corresponde a un "early research preview": el repositorio contiene la model card y un whitepaper técnico, pero no pesos ni código de inferencia (la model card indica explícitamente `inference: false`). Ejecutar el modelo requiere el código de orquestación de Caid y acceso a los modelos de redacción y reparación de la familia (Parti Base y Parti Vision). El tamaño del repositorio es de 0,0 GB, lo que confirma que no se distribuyen artefactos de modelo.

La relevancia actual es limitada pero específica: se trata de un ejemplo temprano de arquitectura multi-agente aplicada a un dominio vertical (planificación de builds de hardware) con un esquema de validación determinista por reglas combinado con reparación generativa. No hay información pública sobre arquitectura interna, parámetros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; `inference: false`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo (tipo de transformer, tamaño, mecanismo de atención o contexto máximo). La model card describe únicamente su papel dentro de un sistema orquestado: Parti Vision redacta el blueprint inicial y Parti Agent se encarga de la fase de comprobación y reparación. El modelo devuelve el blueprint en un campo `record` (con piezas, requisitos e instrucciones de ensamblaje), aplica reparaciones dirigidas a las secciones asociadas a una comprobación fallida y expone los problemas abiertos en un campo `fails`, con un identificador de regla y un mensaje por cada uno.

Tampoco se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo fases de RLHF o DPO. El whitepaper técnico (PDF enlazado en el repositorio) describe en la página 3 un ciclo de reparación con respuestas de modelo guionizadas y en la página 4 el método y los recuentos de las pruebas del validador, pero esos detalles no están reproducidos en la model card.

## Capacidades

- Validación de blueprints de hardware: comprueba referencias a piezas, orden de dependencias entre pasos y coherencia aritmética de los totales de suministro.
- Reparación dirigida: aplica cambios solo a las secciones señaladas por una comprobación fallida y vuelve a validar el plan completo.
- Salida estructurada: devuelve el blueprint en `record` y los problemas abiertos en `fails`, con identificador de regla y mensaje.
- Entrada multimodal indirecta: acepta una petición en texto, un brief escrito opcional con requisitos y restricciones, y una imagen conceptual opcional que se pasa al modelo de redacción de referencia (Parti Vision).
- Integración con agentes: forma parte de un pipeline de orquestación con modelos de redacción y reparación separados.
- No se documentan capacidades de tool calling genérico, razonamiento multi-paso abierto, matemáticas avanzadas ni multilingüismo más allá del inglés.

## Casos de uso

- Revisión previa de planes de montaje: antes de enviar un blueprint a revisión de ingeniería, Parti Agent ejecuta una pasada de comprobación y reparación que detecta referencias a piezas inexistentes, dependencias circulares y descuadres en los totales de suministro.
- Control de calidad en pipelines de documentación técnica: el modelo puede insertarse como paso automático entre la generación del plan (Parti Vision) y la publicación del documento, devolviendo `fails` como lista de incidencias para el revisor humano.
- Detección de errores aritméticos en presupuestos de materiales: la prueba documentada de subir el total de suministro en 1 USD sin modificar las líneas se detectó en 150 de 150 casos, lo que lo hace adecuado como comprobación automática de coherencia de costes.
- Validación de grafos de dependencias en instrucciones de ensamblaje: la prueba de hacer que un paso dependa de sí mismo se detectó en 150 de 150 casos, útil para planes con muchos pasos encadenados.
- Reparación asistida de secciones concretas: cuando una regla falla, el modelo reescribe solo las secciones afectadas en lugar de regenerar todo el plan, lo que reduce el riesgo de introducir cambios no deseados en partes ya validadas.
- Generación de informes de incidencias para revisión humana: el campo `fails` con identificador de regla y mensaje puede volcarse directamente a un sistema de tickets o a un informe de revisión.
- Integración en flujos de aprovisionamiento: los totales de suministro validados pueden alimentar sistemas de compra, siempre que un revisor humano confirme después que las piezas son compatibles entre sí.

## Benchmarks y rendimiento

La model card publica resultados de las pruebas del validador sobre 150 blueprints de referencia. Todos los 150 pasaron la validación antes de la edición; después se hicieron cuatro copias independientes de cada plan y se aplicó una edición a cada copia.

| Edicion aplicada | Detectados / probados |
|---|---|
| Asignar a un paso un ID de pieza inexistente | 150 / 150 |
| Hacer que un paso dependa de sí mismo | 150 / 150 |
| Subir el total de suministro en 1 USD sin cambiar las líneas | 150 / 150 |
| Eliminar un prerrequisito declarado | 0 / 150 |

La model card aclara que estos recuentos miden la detección sobre planes editados y no la frecuencia con la que el modelo genera una reparación correcta. El caso de eliminar un prerrequisito no se detectó porque la regla no tiene dependencia que inspeccionar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican pesos ni tamaño del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible para el modelo en sí; la ejecución requiere el código de orquestación de Caid y acceso a los endpoints de los modelos de redacción y reparación. La model card muestra un comando de ejemplo (`python evaluation/orchestrated_blueprint.py ...`) que escribe el blueprint en la salida estándar y los hallazgos restantes en la salida de error.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (agentes de validación y reparación de planes de hardware). Las alternativas de la misma familia mencionadas en la model card son Parti Base (redacción a partir de texto) y Parti Vision (redacción a partir de texto e imagen), pero no se publican parámetros, contexto, rendimiento ni licencia de ninguna de ellas, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Rol | Parametros | Contexto | Licencia |
|---|---|---|---|---|
| Parti Agent | Validación y reparación de blueprints | no disponible | no disponible | no disponible |
| Parti Base | Redacción a partir de texto | no disponible | no disponible | no disponible |
| Parti Vision | Redacción a partir de texto e imagen | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un early research preview: el repositorio no contiene pesos ni código de inferencia (`inference: false`, tamaño 0,0 GB). No es desplegable de forma autónoma.
- Requiere el código de orquestación propietario de Caid y acceso a los modelos de redacción y reparación de la familia.
- La validación por reglas no detecta prerrequisitos eliminados (0 de 150 en la prueba correspondiente), porque la regla necesita una dependencia que inspeccionar.
- Un valor `clean` igual a `true` solo indica que las comprobaciones no devolvieron hallazgos; un revisor humano debe comprobar igualmente si faltan prerrequisitos y si las piezas encajan y funcionan juntas.
- Los resultados publicados miden detección sobre planes editados, no la calidad de las reparaciones generadas.
- Idioma soportado únicamente inglés.
- Licencia no declarada: no se puede asumir uso comercial permitido sin consultar con el autor.
- No hay información sobre sesgos, riesgo de alucinación en la generación de reparaciones ni límites de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/caid-technologies/parti-agent
- Discusiones: https://huggingface.co/caid-technologies/parti-agent/discussions
- Whitepaper (PDF): https://huggingface.co/caid-technologies/parti-agent/resolve/main/Parti-Agent-Whitepaper.pdf
- Parti Base: https://huggingface.co/caid-technologies/parti-base
- Parti Vision: https://huggingface.co/caid-technologies/parti-vision
