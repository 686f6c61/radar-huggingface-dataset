# GlucoseDao/WHAT_IF_FORECAST-KronLSTM-R.80-10h-planned_bolus-physio_consistency

## Resumen

KronLSTM R.80 es un modelo de series temporales desarrollado por GlucoseDAO que predice la glucosa de un paciente durante las 10 horas siguientes con una resolución de 5 minutos, a partir de su historial de lecturas continuas de glucosa, insulina basal, bolos y carbohidratos. El modelo se publica en formato ONNX con el objetivo explícito de que pueda ejecutarse en un teléfono, y está orientado a la pregunta contrafactual "que pasaria si": anuncia una comida o una dosis extra de insulina y estima el efecto fisiológico resultante.

Técnicamente es una red recurrente KronLSTM que lee el registro del paciente de principio a fin manteniendo una memoria, de modo que cada predicción parte de todo el historial desde el último hueco de un día. R.80 parte de R.66 (el KronLSTM de 10 horas) y añade un canal de plan para dosis planificadas y una pérdida de consistencia de intervención que penaliza respuestas no fisiológicas, como que una comida anunciada baje la glucosa.

Su relevancia radica en que los modelos ajustados solo a los datos aprenden que una comida registrada implica insulina posterior y rebajan la predicción; R.66 reducía en 11 mg/dL la predicción a dos horas para una comida anunciada de 60 g. R.80 corrige ese comportamiento a cambio de ceder hasta 1 punto de MARD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | KronLSTM (red recurrente con memoria de estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria desde el ultimo hueco de un dia del registro) |
| Tipos de cuantizacion | no disponible (los grafos ONNX computan en float32) |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | no disponible |
| Formato de pesos | ONNX (dos grafos: `history.onnx` y `decode.onnx`); el modelo de referencia es PyTorch |

## Arquitectura y entrenamiento

El modelo es un KronLSTM, una red recurrente que procesa el registro del paciente una sola vez, de principio a fin, y mantiene una memoria. Cada predicción se calcula desde todo el historial disponible desde el último hueco de un día completo. Se entrenó desde cero por GlucoseDAO: primero R.66 (KronLSTM de 10 horas) y después el entrenamiento what-if que produce R.80. Los datos de entrenamiento provienen de MetaboNet, AI-READI y la parte de la cohorte iLet excluida de la evaluación.

R.80 añade dos elementos respecto a R.66: un canal de plan que acepta una dosis que el paciente tiene previsto tomar (dato que los registros reales nunca rellenan) y una pérdida de consistencia de intervención. En una cuarta parte de los orígenes de entrenamiento se recalcula la predicción añadiendo una comida o una dosis planificada, y la diferencia debe seguir la fisiología: una comida no puede modificar nada antes de ingerirse ni bajar la glucosa, y una dosis planificada debe quedar dentro de un factor de dos de la curva de acción de la insulina de referencia para ese paciente.

## Capacidades

- Predicción de glucosa a 10 horas vista con resolución de 5 minutos.
- Entrada de historial de glucosa continua, insulina basal, bolos y carbohidratos.
- Respuesta contrafactual a comidas anunciadas: una comida de 60 g eleva la predicción a dos horas unos 45 mg/dL.
- Respuesta contrafactual a dosis planificadas: una dosis de 6 U reduce la predicción a dos horas unos 63 mg/dL.
- Respeto de causalidad temporal: una comida anunciada con una hora de antelación no altera la predicción antes de su ingesta.
- Ejecución en dispositivo móvil mediante el paquete ONNX.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (es un modelo numérico de series temporales).

## Casos de uso

- Simulación what-if de comidas para educación del paciente: el modelo permite mostrar cómo cambia la glucosa prevista al anunciar una comida concreta, útil en aplicaciones de coaching de diabetes que quieran explicar el efecto de los carbohidratos antes de comer.
- Planificación de bolos en herramientas de apoyo a la decisión: dado un registro y una dosis planificada, el modelo estima la reducción esperada de glucosa a dos horas, como entrada informativa para profesionales, nunca como decisión automática.
- Investigación en control fisiológico: la pérdida de consistencia de intervención permite estudiar políticas de dosificación en entornos simulados sin el sesgo de los modelos que rebajan la glucosa ante una comida registrada.
- Evaluación comparativa de modelos de pronóstico de glucosa: el conjunto de 3.173 orígenes de la cohorte iLet corregida y las métricas MARD con y sin carbohidratos anunciados sirven como referencia reproducible para nuevos modelos.
- Inferencia en el teléfono del paciente: los grafos ONNX `history.onnx` y `decode.onnx` permiten ejecutar el pronóstico localmente sin enviar datos clínicos a la nube, lo que reduce exposición de datos sensibles.
- Análisis retrospectivo de cohortes: procesar registros históricos para generar pronósticos a 10 horas y estudiar episodios de hipoglucemia o hiperglucemia con el contexto completo del historial desde el último hueco diario.

## Benchmarks y rendimiento

Evaluación sobre los 3.173 orígenes de pronóstico de la cohorte iLet corregida:

| Metrica | R.80 | R.66 |
|---|---|---|
| MARD 30-120 min sin carbohidratos anunciados | 18,45 % | 18,40 % |
| MARD 30-120 min con carbohidratos anunciados | 18,48 % | 18,12 % |
| Efecto de comida anunciada de 60 g a 2 h | +45 mg/dL aprox. | -11 mg/dL (rebajaba) |
| Efecto de dosis planificada de 6 U a 2 h | -63 mg/dL aprox. | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de series temporales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el paquete está pensado para ejecutarse en un teléfono.
- GPU recomendadas: no disponible; el autor indica que la ruta de GPU usada por los evaluadores computa en bfloat16.
- Cabe en GPU de consumo: no disponible como dato explícito, pero el objetivo declarado es la ejecución en dispositivo móvil mediante ONNX en float32.
- Opciones de despliegue: runtime ONNX (los dos grafos `history.onnx` y `decode.onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se advierte que los grafos ONNX en float32 difieren en unos pocos mg/dL respecto a la ruta GPU en bfloat16 usada para las cifras de precisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KronLSTM R.80 (este) | no disponible | memoria desde el ultimo hueco diario | MARD 18,45 % sin carbohidratos / 18,48 % con ellos | no disponible | ONNX en Hugging Face |
| KronLSTM R.66 | no disponible | 10 horas de pronostico | MARD 18,40 % / 18,12 % | no disponible | no disponible en la informacion |
| Otros modelos de pronostico de glucosa | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es frente a R.66, su predecesor directo: R.80 empeora ligeramente el MARD (hasta 1 punto) a cambio de respuestas fisiológicamente correctas ante comidas y dosis planificadas.

## Limitaciones y advertencias

- Es un modelo de investigación y no un dispositivo médico; el autor prohíbe explícitamente usarlo para decidir dosis de insulina.
- Una comida o dosis ya registrada en el historial en el origen del pronóstico apenas mueve la predicción; esa ruta no se entrenó.
- El canal de plan recibe dosis que los datos reales nunca rellenan, por lo que su comportamiento fuera de las condiciones de entrenamiento no está caracterizado.
- Las cifras de precisión provienen de la ruta GPU en bfloat16; los grafos ONNX en float32 difieren en unos pocos mg/dL, y las comprobaciones de conversión miden la conversión, no la precisión del pronóstico.
- No hay información sobre sesgos, cobertura demográfica de los conjuntos de entrenamiento (MetaboNet, AI-READI, iLet) ni sobre el rendimiento en poblaciones fuera de esas cohortes.
- La licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial.
- No se especifican parámetros totales, requisitos de memoria ni latencias, lo que impide dimensionar despliegues en producción con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/GlucoseDao/WHAT_IF_FORECAST-KronLSTM-R.80-10h-planned_bolus-physio_consistency
- Documentación de entradas y ejemplo de inferencia: `ONNX.md` dentro del repositorio del modelo en Hugging Face.
