# ml-motionsense/ml-motionsense-har

## Resumen

`ml-motionsense/ml-motionsense-har` es un conjunto de clasificadores clásicos de aprendizaje automático (Extra Trees y SVM con kernel RBF) entrenados para reconocimiento de actividad humana (HAR) a partir de sensores de movimiento de telefonía móvil. El autor, `ml-motionsense`, lo publica como proyecto de la asignatura CIE 317 Machine Learning y declara haberlo preparado con asistencia de IA.

El modelo clasifica seis actividades —caminar (`wlk`), correr (`jog`), subir escaleras (`ups`), bajar escaleras (`dws`), sentado (`sit`) y de pie (`std`)— a partir de ventanas de 2,56 s con 128 muestras a 50 Hz y 12 canales, de las que se extraen 192 características con la función `gravity_v1` del módulo `har.py`. Se distribuyen cuatro artefactos `joblib`: un modelo de fase 1 entrenado sobre MotionSense (24 personas), un modelo cross-device (49 personas, 3 teléfonos) y dos modelos adaptados que añaden las grabaciones de los cuatro miembros del equipo, entrenados con Extra Trees y con SVM.

Su relevancia es acotada: no es un modelo fundacional ni una red neuronal, sino un artefacto tabular de scikit-learn 1.10.0 que sirve como referencia reproducible de HAR con sensores inerciales y como ejemplo de adaptación cross-device mediante una función de armonización de frecuencia (`harmonise.from_50hz`). Con 0 descargas y 0 likes en el momento de la consulta, su interés es fundamentalmente académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos clásicos de scikit-learn: Extra Trees (bosque de árboles extremadamente aleatorizados) y SVM con kernel RBF; clasificación tabular sobre 192 características |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de ventanas de 2,56 s (128 muestras a 50 Hz, 12 canales) por predicción |
| Tipos de cuantizacion | no disponible; los artefactos se serializan en `joblib`, no en formatos cuantizados |
| Idiomas soportados | no disponible (la tarea no es lingüística; las etiquetas de actividad están en inglés) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`phase1_model.joblib`, `phase2_cross_device.joblib`, `phase2_adapted_all_team.joblib`, `phase2_adapted_all_team_svm.joblib`) |

## Arquitectura y entrenamiento

No hay red neuronal ni transformer: se trata de dos familias de clasificadores supervisados de scikit-learn aplicadas a vectores de 192 características tabulares extraídas de ventanas deslizantes de 2,56 s. La ventana contiene 128 muestras a 50 Hz en 12 canales; las características provienen de la función `gravity_v1` definida en `har.py`. Los modelos de la fase 2 aplican primero `harmonise.from_50hz` sobre los datos de entrada para homogeneizar la frecuencia de muestreo entre dispositivos.

El entrenamiento se apoya en cuatro fuentes de datos: MotionSense (Malekzadeh et al., 2019), con 24 personas; Shoaib et al. (2014); RealWorld (Sztyler y Stuckenschmidt, 2016), accedido a través de DAGHAR; y grabaciones propias del equipo. El modelo de fase 1 usa MotionSense; el modelo cross-device amplía a 49 personas y tres teléfonos; los dos modelos adaptados añaden las grabaciones de los cuatro miembros del equipo. No se documentan número de tokens (no procede), técnicas de RLHF/DPO ni procesos de ajuste alineados, al tratarse de aprendizaje supervisado clásico con validación *leave-one-subject-out* sobre los cuatro participantes del equipo.

## Capacidades

- Clasificación de seis actividades humanas: caminar (`wlk`), correr (`jog`), subir escaleras (`ups`), bajar escaleras (`dws`), sentado (`sit`) y de pie (`std`).
- Entrada tabular: ventanas de 2,56 s con 128 muestras a 50 Hz y 12 canales, vectorizadas en 192 características.
- Adaptación cross-device: las variantes de fase 2 incorporan armonización de frecuencia mediante `harmonise.from_50hz`.
- Inferencia por lotes sobre listas de ventanas (`har.predict(model, W)`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües, de visión ni de audio; la entrada es exclusivamente señal inercial tabulada.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorización de actividad en aplicaciones móviles de salud: el modelo clasifica en tiempo real ventanas de 2,56 s procedentes del acelerómetro y giroscopio del teléfono y permite construir informes diarios de actividad física (caminar, correr, escaleras, sedestación y bipedestación).
- Detección de sedentarismo en estudios de bienestar: las clases `sit` y `std` permiten cuantificar tiempo sentado frente a tiempo de pie con actualizaciones cada 2,56 s, útiles para recordatorios de pausa activa.
- Adaptación a dispositivos heterogéneos: las variantes de fase 2, entrenadas con 49 personas y tres teléfonos y con armonización a 50 Hz, sirven de base para despliegues donde el parque de terminales es diverso.
- Investigación académica en HAR: como línea base clásica frente a modelos profundos, con métrica documentada (macro-F1) y protocolo *leave-one-subject-out* reproducible.
- Prototipado rápido sin GPU: al ser artefactos de scikit-learn cargados con `joblib`, se ejecutan en CPU y permiten validar pipelines de características (`gravity_v1`) antes de invertir en entrenamiento neuronal.
- Integración en pipelines de análisis de grabaciones: la API `har.load_recordings` + `har.make_windows` + `har.predict` permite procesar carpetas de grabaciones convertidas al formato MotionSense en scripts de análisis por lotes.
- Sistemas de detección de caídas o cambios de estado postural (sentado/de pie) como componente previo, aunque el modelo no incluye una clase específica de caída y requeriría entrenamiento adicional.

## Benchmarks y rendimiento

Métricas publicadas por el autor: macro-F1 sobre los teléfonos propios del equipo, media de cuatro personas, con la persona evaluada siempre fuera del entrenamiento.

| Datos de entrenamiento | Extra Trees | SVM (RBF) |
|---|---|---|
| Modelo de fase 1 sin cambios | 0,679 | 0,700 |
| Cross-device | 0,769 | 0,761 |
| Cross-device + resto de miembros del equipo | 0,789 | 0,805 |

Notas: los dos ficheros adaptados se entrenaron con los cuatro miembros del equipo, por lo que no hay sujeto reservado para evaluarlos; su puntuación esperada es la de la última fila, medida dejando una persona fuera cada vez. Sin las 13 grabaciones del equipo que no se parecen a grabaciones originales de teléfono (temporización perfectamente uniforme y gravedad ruidosa), el modelo cross-device + equipo obtiene 0,839 con Extra Trees.

No se han publicado resultados en benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU y los modelos son artefactos `joblib` de Extra Trees y SVM sobre vectores de 192 características.
- GPU recomendadas: ninguna; no se requiere GPU.
- Cabe en cualquier equipo: incluso en Raspberry Pi o en el propio teléfono si se porta el modelo, dado el tamaño reducido de los clasificadores.
- Despliegue: scikit-learn 1.10.0 obligatorio según la model card (`pip install -r requirements.txt`), con carga vía `joblib`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible; el coste esperado por ventana es de microsegundos a milisegundos por inferencia de árboles o SVM, pero el autor no publica mediciones.
- Coste de características: cada ventana de 128 muestras × 12 canales se transforma en 192 características con `gravity_v1`, paso que domina el coste computacional frente a la predicción.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ml-motionsense/ml-motionsense-har` | Extra Trees / SVM (scikit-learn) | no disponible | Ventana de 2,56 s (128×12) | Macro-F1 0,679-0,805 en 4 sujetos propios | no disponible | Hugging Face (0 descargas) |
| HAR basado en CNN/LSTM sobre MotionSense (referencias habituales de la literatura) | Red neuronal | no disponible | Ventanas temporales | no disponible | no disponible | Literatura académica / repos públicos |
| DAGHAR (agregador de datasets HAR) | Conjunto de datasets de referencia | no aplica | Sensores inerciales | no aplica | no disponible | Fuente citada por el autor |

El autor no publica comparativas frontales con otros modelos de HAR; los datos de alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: la model card advierte de que no se encontró licencia para los datos de Shoaib et al., por lo que deben revisarse los términos antes de redistribuir los modelos.
- Riesgo para la cadena de suministro: los ficheros `joblib` pueden ejecutar código al cargarse; la propia model card indica que solo se carguen desde fuentes de confianza.
- Muestra de evaluación pequeña: cuatro personas de test; diferencias de unas pocas centésimas no son concluyentes.
- Clase débil: caminar (`wlk`) se confunde a menudo con escaleras, sobre todo en un pequeño número de grabaciones.
- Datos sintéticos o atípicos: 13 grabaciones del equipo usadas en entrenamiento y test no se parecen a grabaciones reales de teléfono (temporización perfectamente uniforme, gravedad ruidosa); eliminarlas sube el macro-F1 de 0,789 a 0,839 en Extra Trees.
- Modelos adaptados sin test independiente: al entrenarse con los cuatro miembros del equipo, no queda sujeto reservado para evaluarlos; las cifras son estimaciones *leave-one-out*.
- Dependencia de versión: se exige scikit-learn 1.10.0; otras versiones pueden romper la compatibilidad de los artefactos `joblib`.
- Sin características de robustez documentadas: no se informa de calibración, umbrales de confianza ni detección de actividad fuera de las seis clases.
- Idiomas y dominio: etiquetas y documentación en inglés; el modelo no procesa texto ni imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/ml-motionsense/ml-motionsense-har
- MotionSense (Malekzadeh et al., 2019): no disponible (referencia bibliográfica citada en la model card, sin URL)
- Shoaib et al. (2014): no disponible (referencia bibliográfica citada, sin URL)
- RealWorld (Sztyler y Stuckenschmidt, 2016), vía DAGHAR: no disponible (referencia citada, sin URL)
- Repositorio o paper del proyecto CIE 317: no disponible
