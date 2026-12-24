# averiicsystems/OCTIGARD

## Resumen

OCTIGARD es una especificación de hardware (no un modelo de lenguajes) publicada por AVERIIC SYSTEMS, empresa de ingeniería de sistemas e investigación con sede en Brisbane (Australia) fundada por Jonathan M.M. Kayomba. Se describe como un "guarded-fabric chip" con 8 celdas, guardas independientes, acuerdos en vivo y comportamiento fail-closed, es decir, un diseño de interconexión verificable orientado a aislar y controlar el tráfico entre celdas de cómputo.

La entrada en Hugging Face actúa como espejo público de la especificación, cuya fuente de verdad es el repositorio de GitHub del proyecto. La versión actual es OCTIGARD V1 (especificación v1.0), con una suite de verificación de 120 pruebas que el autor declara superadas en su totalidad, y bloques RTL para reenvío de fabric, admisión de memoria, máquina de estados de guarda, sesión/época y recorrido de tabla de regiones (secciones 33 a 37 de la especificación).

Es relevante ahora porque el autor ha incorporado parches de red team (RT-01 a RT-11 y RT-13) y mantiene abierto RT-12 (severidad media) como decisión del propio autor, lo que indica un proceso de endurecimiento activo. No se trata de un modelo de IA: no hay parámetros, contexto, arquitectura de red neuronal ni datos de entrenamiento asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: especificación de chip de hardware (guarded fabric, 8 celdas con guardas independientes), no un modelo de red neuronal |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Other: licencia de evaluación, pruebas públicas gratuitas, uso comercial sujeto a licencia de AVERIIC SYSTEMS |
| Formato de pesos | No aplica: la especificación y los bloques RTL se distribuyen en el repositorio de GitHub; no hay pesos |

## Arquitectura y entrenamiento

La descripción disponible indica que OCTIGARD es un "guarded-fabric chip" con 8 celdas, guardas independientes, acuerdos en vivo y comportamiento fail-closed. La especificación v1.0 incluye bloques RTL (secciones 33 a 37) para el reenvío de fabric, la admisión de memoria, la máquina de estados de guarda, el control de sesión/época y el recorrido de la tabla de regiones. No se detalla la tecnología de proceso, el número de puertos, el ancho de banda ni la frecuencia de reloj en la información disponible.

El proyecto se presenta como una especificación de sistemas con una suite de verificación de 120 pruebas, declarada 120/120 en la actualización del 20 de diciembre de 2026. Se han aplicado parches de red team RT-01 a RT-11 y RT-13; RT-12 (severidad media) permanece abierto por decisión de su autor. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de inferencia, porque el objeto no es un modelo de aprendizaje automático.

## Capacidades

- Aislamiento de interconexión entre 8 celdas mediante guardas independientes.
- Negociación de "acuerdos en vivo" (live agreements) entre celdas.
- Comportamiento fail-closed de la máquina de estados de guarda.
- Reenvío de fabric entre celdas.
- Admisión de memoria controlada por la fabric.
- Gestión de sesiones y épocas (session/epoch) para delimitar comunicaciones.
- Recorrido de tabla de regiones.
- Suite de verificación con 120 pruebas declaradas como superadas.
- No se describen capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo, al no ser un modelo de IA.

## Casos de uso

- Integración en SoC de 8 celdas: usar las guardas independientes de OCTIGARD para aislar dominios de cómputo que no deben intercambiar datos directamente, aplicando reglas de admisión de memoria por celda.
- Diseño de interconexión segura en FPGA de evaluación: los bloques RTL de reenvío de fabric y de la máquina de estados de guarda permiten prototipar el comportamiento fail-closed antes de fabricar silicio.
- Auditoría de diseño mediante la suite de verificación: las 120 pruebas se pueden ejecutar como criterio de aceptación para validar la conformidad de una implementación con la especificación v1.0.
- Verificación de sesiones y épocas: usar el bloque de session/epoch para garantizar que las comunicaciones entre celdas caducan y no reutilizan credenciales en entornos multi-tenant.
- Validación de tabla de regiones: aplicar el recorrido de tabla de regiones para forzar que cada acceso a memoria se compruebe contra un mapa de regiones autorizadas.
- Revisión de seguridad con red team: incorporar los parches RT-01 a RT-11 y RT-13 como base de pruebas de penetración hardware, verificando el estado de RT-12 antes de cualquier despliegue.
- Evaluación comercial bajo licencia: emplear la licencia de evaluación para pruebas públicas gratuitas y solicitar licencia de AVERIIC SYSTEMS antes de integrar OCTIGARD en un producto comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de verificación declarados son los de la suite propia: 120 pruebas, 120/120 superadas (actualización del 20 de diciembre de 2026). No hay cifras de rendimiento de fabric (latencia, throughput, frecuencia, energía) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no es un modelo de IA; no hay requisitos de GPU).
- GPU recomendadas: no aplica.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: según el autor, el repositorio canónico de GitHub (`averiicsystemshub/OCTIGARD`) es la fuente de verdad para la especificación y los bloques RTL; el autor no documenta herramientas de despliegue concretas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se identifican en la información proporcionada modelos o especificaciones comparables de la misma categoría (chip de fabric con guardas independientes y comportamiento fail-closed) que permitan una comparación tabulada.

| Criterio | OCTIGARD V1 | Alternativas |
|---|---|---|
| Categoría | Especificación de chip (guarded fabric, 8 celdas) | No disponible |
| Parámetros / contexto | No aplica | No disponible |
| Licencia | Evaluación; comercial bajo licencia de AVERIIC SYSTEMS | No disponible |
| Disponibilidad | Entrada pública en Hugging Face y repositorio GitHub | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguajes: carece de parámetros, ventana de contexto, cuantizaciones e idiomas; no debe evaluarse como un LLM.
- Sesgos conocidos: no disponible; no hay evaluación de sesgos publicada.
- Riesgo de alucinación: no aplica al modelo; sí aplica a cualquier descripción generada sobre su funcionamiento externo sin verificar la especificación.
- Parche RT-12 (severidad media) permanece abierto por decisión del autor; conviene revisarlo antes de producción.
- La suite de 120 pruebas es declarada por el autor (120/120) y no se acompaña de resultados reproducibles externos en la información disponible.
- Licencia restrictiva: uso comercial requiere licencia explícita de AVERIIC SYSTEMS; las pruebas públicas son gratuitas.
- La fuente de verdad es el repositorio de GitHub, no la entrada de Hugging Face; esta última se describe como espejo público.
- No hay documentación disponible sobre proceso tecnológico, rendimiento físico ni certificación de silicona; el artefacto es una especificación y RTL.

## Enlaces

- Hugging Face: https://huggingface.co/averiicsystems/OCTIGARD
- Repositorio GitHub canónico: https://github.com/averiicsystemshub/OCTIGARD
- Contacto del autor: averiicsystems@gmail.com
- Paper, blog o demo: no disponible en la información proporcionada.
