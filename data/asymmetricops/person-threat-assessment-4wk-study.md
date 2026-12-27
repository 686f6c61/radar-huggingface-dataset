# asymmetricOps/person-threat-assessment-4wk-study

## Resumen

`asymmetricOps/person-threat-assessment-4wk-study` es un modelo estadístico, no una red neuronal generativa, publicado por el usuario asymmetricOps en Hugging Face. Su objetivo es ordenar una cola de revisión en equipos de evaluación de amenazas: a partir de 13 semanas de comportamientos de alerta codificados, asigna una prioridad de revisión para las 4 semanas siguientes a personas que ya han sido derivadas. Toda decisión final recae en un evaluador humano formado.

Técnicamente combina un modelo oculto de Markov (HMM) que estima el estado oculto de la persona a partir de ocho comportamientos semanales con una regresión logística que integra esa estimación en la semana 13 junto con una puntuación de factores de protección. El repositorio se distribuye con los ajustes del modelo en JSON y un cuaderno de Jupyter con el simulador, el entrenamiento y todos los resultados.

El modelo está entrenado y evaluado exclusivamente sobre casos simulados: 38.289 casos de entrenamiento, de los cuales 278 presentan un incidente en las 4 semanas siguientes. El propio autor advierte de que no ha sido validado con casos reales y de que no debe usarse para decisiones sobre personas reales sin un proceso previo de validación. Su relevancia actual es metodológica: sirve como banco de pruebas y material de formación para diseñar procesos de triaje, más que como herramienta operativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HMM (modelo oculto de Markov) para estimar el estado oculto + regresion logistica para la prioridad de revision |
| Parametros totales | No disponible (los ajustes estan en `02_person_model_4wk.json`; no se indica el numero de coeficientes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (entrada tabular de 13 semanas de 8 comportamientos codificados) |
| Tipos de cuantizacion | No disponible (no procede: no hay pesos de red neuronal) |
| Idiomas soportados | Ingles (etiquetas y documentacion; la entrada son codigos numericos) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`02_person_model_4wk.json`) con los ajustes; codigo y simulador en `02_person_threat_assessment.ipynb` |

## Arquitectura y entrenamiento

El pipeline tiene dos etapas. Primero, un modelo oculto de Markov modela cinco estados ocultos por los que transitan las personas simuladas, estimando en cada caso el estado más probable a partir de ocho comportamientos de alerta observados semanalmente. Segundo, una regresión logística combina la estimación del HMM en la semana 13 con una puntuación de factores de protección para producir la prioridad de revisión de las próximas 4 semanas. Los umbrales de revisión se derivan solo de los casos de entrenamiento, y los casos con menos de 6 semanas de información se enrutan a la categoría "Gather more information" y nunca deben interpretarse como de riesgo bajo.

Los datos de entrenamiento provienen de un simulador incluido en el cuaderno: 38.289 casos, de los que 278 tienen un incidente en 4 semanas. Las tasas de comportamiento y el resto de ajustes de la simulación son inventados y no procede de datos de personas reales. Los comportamientos de alerta están simplificados a partir de la investigación publicada (Meloy et al., 2012) y el autor indica explícitamente que no es el TRAP-18 ni lo sustituye. No se menciona el uso de RLHF ni de DPO, algo esperable en un modelo de regresión logística. El autor advierte además de que el modelo no ha pasado la auditoría NIST AI RMF que sí se aplicó al modelo de 13 semanas, que falló 3 de 7 comprobaciones.

## Capacidades

- Clasificación y ordenación de casos ya derivados en una cola de revisión con horizonte de 4 semanas.
- Estimación de estado oculto semanal mediante HMM a partir de 8 comportamientos codificados.
- Cálculo de precisión media y métricas de detección por umbral (por ejemplo, captura en el 5% superior).
- Simulación de cargas de trabajo para ejercicios de formación y simulacros de mesa.
- Análisis de sensibilidad sobre umbrales, tamaño de carga de casos e información ausente.
- Evaluación de qué variable conviene recoger mejor (informes más frecuentes, más datos de protección).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Multilingüe: no; el modelo está documentado en inglés y opera sobre códigos numéricos.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- **Ejercicios de simulación de mesa:** generar cargas de casos simulados con resultados conocidos y comparar las prioridades del equipo con las del modelo para detectar sesgos de criterio.
- **Diseño de procesos de revisión:** analizar cómo cambian los umbrales, el tamaño de la cola y la información ausente el número de aciertos y de falsas alertas antes de fijar un procedimiento.
- **Planificación de recogida de datos:** medir cuánto mejora la ordenación si se aumenta la frecuencia de informes o se recoge mejor la información de protección.
- **Formación de evaluadores:** usar los casos simulados como material didáctico para calibrar el juicio humano frente a una línea base estadística.
- **Punto de partida para un modelo propio:** sustituir los casos simulados del cuaderno por casos codificados propios, refitando el modelo con datos de la organización.
- **Análisis de equidad y de errores por grupo:** revisar la tasa de falsas alertas por subgrupos antes de fijar umbrales, tal como propone el propio autor.
- **Auditoría metodológica interna:** documentar las limitaciones de un enfoque de triaje basado en HMM y regresión logística frente a alternativas más complejas.

## Benchmarks y rendimiento

Los resultados se obtuvieron sobre 120.000 casos simulados nuevos con 847 incidentes (0,72%). El AUC sobre 20.618 casos de test retenidos es 0,902, aunque solo 159 de ellos presentan incidente.

| Modelo | AUC | Rango del 95% | Precisión media | Capturados en el 5% superior |
|---|---|---|---|---|
| Solo psicometría | 0,610 | 0,589 a 0,626 | 0,012 | 11,9% |
| Modelo 13 semanas, puntuaciones reutilizadas | 0,895 | 0,884 a 0,905 | 0,085 | 57,3% |
| Entradas del modelo de 13 semanas, reentrenado | 0,892 | 0,880 a 0,902 | 0,087 | 56,2% |
| **Este modelo** | **0,905** | 0,895 a 0,914 | 0,093 | 59,3% |
| Mejor resultado posible con esta evidencia | 0,908 | 0,899 a 0,917 | 0,094 | 59,6% |

Lecturas clave que aporta el autor: la mejora sobre las puntuaciones reutilizadas es pequeña (0,011 de AUC, rango del 95% de 0,007 a 0,015); solo el 8,6% de las alertas "Review now" son verdaderas (aproximadamente 1 de cada 12), aunque capturan el 56% de los incidentes; el modelo marca el 8,0% de casos inocuos con vigilancia estrecha y el 2,7% del resto; y la precisión global es engañosa, ya que no marcar a nadie daría más del 99% de precisión sin capturar nada. La ordenación aleatoria obtendría aproximadamente 0,007 de precisión media.

## Requisitos de hardware

- No requiere GPU: los ajustes caben en memoria en un archivo JSON pequeño y la inferencia es una combinación de matriz de transición y regresión logística.
- Cualquier CPU moderna gestiona 120.000 casos en segundos o minutos según la implementación.
- No aplica cuantización (no hay pesos de red neuronal).
- Opciones de despliegue: ejecución directa del cuaderno de Jupyter; cualquier entorno Python con bibliotecas estándar de probabilidad y regresión.
- Latencia y throughput no publicados; por la naturaleza del modelo, el coste dominante será la carga de datos, no la inferencia.
- Compatible con despliegue en contenedores, funciones serverless o pipelines de análisis por lotes.

## Comparativa con modelos similares

No hay modelos comparables publicados con la misma arquitectura y el mismo objetivo en la información proporcionada. Las referencias que cita el propio repositorio son el modelo de 13 semanas del mismo autor (con AUC 0,895 reutilizando puntuaciones y 0,892 reentrenado) y la línea base de psicometría (AUC 0,610). Frente a ellos, este modelo añade una ventana de 4 semanas hacia delante y mejora ligeramente. Como referencias externas, el autor menciona la literatura de Meloy et al. (2012) sobre comportamientos de alerta y aclara que no es el TRAP-18, pero no se ofrecen cifras para una comparación directa.

## Limitaciones y advertencias

- Los resultados dependen íntegramente de las suposiciones del simulador; el rendimiento con casos reales es desconocido.
- El modelo no ha sido validado con casos reales: el propio autor advierte de que no debe usarse para decisiones de vida real hasta completar el proceso de validación descrito.
- La estimación de estado se entrenó con estados ocultos que solo una simulación puede revelar; con casos reales serían necesarios expertos que codificaran esos estados.
- La puntuación máxima alcanzable se calculó con conocimiento de las reglas del simulador y no es un modelo construible para casos reales.
- El modelo no ha pasado la auditoría NIST AI RMF que sí se aplicó al modelo de 13 semanas, que falló 3 de 7 comprobaciones.
- Las tasas de falsas alertas son altas: solo el 8,6% de las alertas de "Review now" son correctas.
- Los casos con menos de 6 semanas de información se asignan a "Gather more information" y nunca deben interpretarse como riesgo bajo.
- El sesgo por vigilancia incrementa las alertas en casos inocuos estrechamente monitorizados (8,0% frente a 2,7%).
- La precisión global elevada es engañosa y no debe usarse como métrica de éxito.
- Fuera de alcance: cribado de público, empleados o candidatos; acciones automáticas; uso como prueba contra una persona.
- Los comportamientos de alerta son una simplificación de la investigación publicada y no sustituyen al TRAP-18.
- Licencia Apache-2.0: permite uso comercial, pero atribución y las advertencias éticas del propio autor siguen siendo relevantes.
- El repositorio tiene 0 descargas y 0 likes; el código no está auditado por terceros ni hay evidencia de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asymmetricOps/person-threat-assessment-4wk-study
- Ajustes del modelo: `02_person_model_4wk.json` (dentro del repositorio)
- Cuaderno con simulador, entrenamiento y resultados: `02_person_threat_assessment.ipynb` (dentro del repositorio)
- Referencia citada en la model card: Meloy et al., 2012 (sobre comportamientos de alerta; sin enlace directo en la información disponible)
- NIST AI RMF: marco citado en la model card, sin enlace directo en la información disponible
