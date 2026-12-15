# averiicsystems/OCTIGARD

## Resumen

OCTIGARD es una entrada publicada en Hugging Face por AVERIIC SYSTEMS (Brisbane, Australia), una iniciativa de ingeniería de sistemas fundada por Jonathan M.M. Kayomba. Según la model card, se describe como "guarded-fabric chip software": un sistema de software para chips de tejido protegido con 8 celdas, guardas independientes, acuerdos en vivo y comportamiento fail-closed (cierre seguro ante fallos).

No se trata de un modelo de lenguaje en el sentido habitual: la información disponible no indica arquitectura de red neuronal, parámetros, ventana de contexto ni datos de entrenamiento. La model card remite a un repositorio de GitHub como fuente de verdad del proyecto, y la entrada de Hugging Face se presenta como una réplica pública del mismo.

Su relevancia actual es limitada desde el punto de vista de evaluación de modelos de IA: no hay pipeline declarado, ni licencia estándar de modelo, ni idiomas soportados, ni descargas o valoraciones. Cualquier evaluación técnica debería hacerse consultando el repositorio de GitHub, no esta ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "guarded-fabric chip software" con 8 celdas y guardas independientes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | licencia de evaluación: pruebas públicas gratuitas, uso comercial requiere licencia de AVERIIC SYSTEMS |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de modelo de lenguaje, ni un proceso de entrenamiento, ni datos de preentrenamiento, ajuste fino o alineación (RLHF/DPO). La única descripción técnica disponible es la caracterización del sistema como "guarded-fabric chip software" con 8 celdas, guardas independientes, acuerdos en vivo y comportamiento fail-closed.

No hay información sobre número de tokens de entrenamiento, composición del dataset, innovaciones de inferencia (decodificación especulativa, atención lineal, etc.) ni sobre el formato de los artefactos publicados. La fuente de verdad declarada es el repositorio de GitHub del proyecto.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- La única capacidad descrita es de tipo sistemas: gestión de 8 celdas con guardas independientes, acuerdos en vivo y operación fail-closed.

## Casos de uso

- Evaluación de software de tejido protegido: el sistema podría emplearse para probar mecanismos de guarda independiente por celda en entornos de laboratorio, dado que la licencia de evaluación permite pruebas públicas gratuitas.
- Prototipado de políticas fail-closed: los "acuerdos en vivo" descritos sugieren un uso en escenarios donde el sistema debe cerrarse de forma segura ante condiciones no acordadas, aplicable a validación de contratos entre componentes.
- Investigación en arquitecturas de chips con aislamiento por celda: las 8 celdas con guardas independientes permiten estudiar aislamiento de fallos entre dominios.
- Integración en pipelines de verificación de sistemas embebidos: el comportamiento fail-closed es adecuado para comprobaciones previas a despliegue donde un fallo debe detener el flujo.
- Docencia y formación en ingeniería de sistemas: la licencia de evaluación gratuita facilita su uso en entornos académicos para ilustrar diseño de guardas y acuerdos en vivo.
- Evaluación comparativa de software de seguridad: puede servir como referencia en estudios sobre mecanismos de cierre seguro, siempre que se obtenga la licencia correspondiente si el uso deja de ser de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se describe un modelo de red neuronal ni pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la model card no menciona servidores de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no identifica modelos comparables de la misma categoría ni permite establecer una comparación técnica con alternativas.

## Limitaciones y advertencias

- La entrada de Hugging Face no contiene información sobre arquitectura, parámetros, contexto, idiomas ni formatos de pesos, por lo que no es evaluable como modelo de IA.
- La licencia no es estándar: las pruebas públicas son gratuitas, pero el uso comercial exige una licencia de AVERIIC SYSTEMS; conviene revisar los términos exactos antes de cualquier despliegue.
- La model card declara que el repositorio de GitHub es la fuente de verdad; la entrada de Hugging Face puede estar desactualizada o ser incompleta.
- No hay descargas ni valoraciones registradas, ni pipeline declarado, lo que impide verificar el uso real del artefacto.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma porque no se describe un modelo de lenguaje.
- Cualquier afirmación sobre capacidades debe contrastarse con el repositorio canónico antes de llevarla a producción.

## Enlaces

- Hugging Face: https://huggingface.co/averiicsystems/OCTIGARD
- Repositorio GitHub (fuente de verdad declarada): https://github.com/averiicsystemshub/OCTIGARD
