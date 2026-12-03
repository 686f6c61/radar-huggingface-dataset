# delvek/versalit-rca-1

## Resumen

Versalit RCA-1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 128.168.192 parámetros totales y unos 33,8 millones activos por token, entrenado desde cero en PyTorch puro por Delvek de Sousa (UFPA). Su propósito no es la generación de texto generalista, sino actuar como la política de un agente ReAct que diagnostica la causa raíz de tormentas de alarmas en una red 5G simulada, identificando la clase de fallo y el elemento de red responsable entre diez categorías predefinidas.

El modelo resuelve un problema acotado pero técnicamente exigente: leer observaciones devueltas por herramientas (consultas de alarmas, KPIs, topología y resúmenes de especificaciones 3GPP/O-RAN) y emitir una línea de razonamiento seguida de una acción en JSON, hasta cerrar el episodio con hipótesis ranqueadas mediante `final_answer`. No emplea ningún modelo base de terceros: tokenizador, arquitectura y entrenamiento son propios, con un contexto de 3.072 tokens.

Su relevancia radica en demostrar que un modelo pequeño entrenado desde cero y ajustado de forma supervisada sobre un profesor scriptado puede igualar a ese profesor en precisión de clase de fallo (FLA@1 de 0,970 frente a 0,960) dentro de su propio simulador, con un coste de entrenamiento que cabe en una única RTX 3060 de 12 GB. La contrapartida, explícita en la model card, es que no transfiere a datos de red reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only MoE: 18 capas (8 densas + 10 MoE), 14 expertos top-2, GQA + RoPE, SwiGLU |
| Parametros totales | 128.168.192 |
| Parametros activos | 33,8 millones por token |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con mezcla de expertos dispersa: 18 capas en total, de las cuales 8 son densas y 10 son MoE con 14 expertos y enrutamiento top-2. Incorpora Grouped Query Attention (GQA) con RoPE para el posicionamiento y activación SwiGLU en las capas feed-forward. El modelo se entrenó desde una inicialización aleatoria, sin partir de ningún checkpoint preexistente, con un tokenizador propio.

El entrenamiento siguió una estrategia de crecimiento progresivo: arrancó con 53 millones de parámetros ajustados sobre 500 episodios de un profesor scriptado, y después creció a 93M y finalmente a 128M copiando bloques y expertos con ruido pequeño en los expertos y enrutadores nuevos. La fase final consistió en tres épocas sobre 2.000 episodios, equivalentes a 4,4 millones de tokens con 1 millón supervisados. La función de pérdida solo computa los segmentos correspondientes a las líneas de razonamiento y acción, no las observaciones. Los datos son 100% sintéticos, generados por el simulador 5G SA del propio proyecto (6 sitios), y el profesor es un conjunto de reglas con acceso privilegiado a las evidencias del simulador, mientras que el modelo solo ve las observaciones de las herramientas. Todo el entrenamiento se ejecutó en una RTX 3060 de 12 GB.

## Capacidades

- Generación de trazas de razonamiento en formato ReAct: emite líneas de pensamiento seguidas de acciones en JSON estructurado.
- Uso de herramientas (tool calling) con cinco herramientas definidas: `query_alarms`, `get_KPI`, `check_topology`, `lookup_3gpp_spec` y `final_answer`.
- Razonamiento multi-paso: encadena turnos de acción-observación hasta cerrar el episodio con una respuesta final.
- Diagnóstico de causa raíz sobre diez clases de fallo: `fiber_cut`, `handover_failure`, `ue_drop_coverage`, `ric_xapp_conflict`, `amf_overload`, `cell_misconfig`, `clock_sync_loss`, `du_crash_loop`, `slice_misconfig` y `external_interference`.
- Identificación del elemento de red culpable, además de la clase de fallo, con hasta tres hipótesis ranqueadas y su nivel de confianza.
- Capacidad multilingüe: limitada al inglés según la model card.
- No dispone de visión, audio, modo thinking explícito ni capacidades de propósito general fuera del protocolo del agente.

## Casos de uso

- Diagnóstico automatizado de tormentas de alarmas en laboratorios 5G simulados: el modelo lee el resumen inicial de alarmas y consulta KPIs y topología para emitir hipótesis de causa raíz, adecuado porque su entrenamiento se realizó íntegramente sobre este tipo de episodios.
- Investigación en agentes ReAct de dominio acotado: sirve como referencia reproducible de cómo un modelo de 128M entrenado desde cero puede ejecutar un bucle de herramientas con acciones en JSON, útil para estudiar políticas de agente sin depender de LLM de gran tamaño.
- Generación de datos sintéticos de trayectorias de diagnóstico: sus trazas acción-observación pueden emplearse para aumentar corpus de entrenamiento de otros modelos en el mismo simulador.
- Evaluación de protocolos de agente: al reproducir las 100 trayectorias byte a byte en la misma GPU y semilla (RTX 3060, semilla 42), permite comparar cambios de scaffold o de decodificación con una línea base estable.
- Formación y docencia en operaciones de red: el modelo ilustra el flujo de diagnóstico de fallos 5G (corte de fibra, sobrecarga de AMF, pérdida de sincronía de reloj) mediante consultas guiadas a herramientas.
- Pruebas de integración de simuladores de red: puede actuar como cliente automatizado que ejercita las herramientas del simulador y valida que las respuestas de alarmas, KPIs y topología son coherentes.
- Prototipado de asistentes de NOC (centro de operaciones de red) en entornos de staging, siempre que los datos provengan del simulador y no de una red en producción.

## Benchmarks y rendimiento

Los resultados se miden sobre 200 escenarios de prueba (20 por clase de fallo) generados con semilla distinta a la de entrenamiento. FLA@k indica que la clase verdadera está entre las k primeras hipótesis; "clase + elemento" exige acertar además el elemento de red en la primera hipótesis.

| Conjunto | FLA@1 | FLA@3 | Clase + elemento |
|---|---|---|---|
| Escenarios 100-199 (n=100), nunca usados en la elección del checkpoint | 0,970 ± 0,033 | 0,990 | 0,770 ± 0,082 |
| Todos los 200 escenarios | 0,955 ± 0,029 | 0,965 | 0,740 ± 0,061 |
| Profesor scriptado (reglas con acceso privilegiado), 200 escenarios | 0,960 ± 0,027 | 0,975 | 0,880 ± 0,045 |
| Qwen2.5-3B-Instruct como agente, sin ajuste (escenarios 0-39) | 0,000 | 0,000 | 0,000 |

Los intervalos ± son intervalos binomiales de 95%. En la clase de fallo el modelo empata con el profesor que imitó, pero queda 14 puntos por detrás en el elemento exacto (0,740 frente a 0,880), principalmente en fallos de célula donde células vecinas del mismo sitio se confunden. El resultado de Qwen2.5-3B (cuantizado en 4 bits y sin ajuste al protocolo) refleja que ninguno de los 40 episodios alcanzó `final_answer`, lo que evidencia la dificultad del protocolo más que una superioridad del RCA-1 frente a un LLM ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 128M parámetros en safetensors el peso ronda los 0,5 GB, por lo que en fp32 cabría holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU de entrenamiento documentada: una única RTX 3060 de 12 GB, que fue suficiente para todo el pipeline (crecimiento y ajuste final).
- Cabe en GPU consumer: sí, por tamaño; la model card confirma ejecución en RTX 3060.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio usa PyTorch, tokenizers, safetensors y networkx.
- Latencia y throughput: no disponibles. La model card menciona que cada episodio tiene una duración que no se detalla en la información proporcionada.
- Reproducibilidad: en la misma GPU (RTX 3060, semilla 42) reproduce las 100 trayectorias byte a byte con decodificación muestreada a temperatura 0,3; en otra GPU o en CPU las trayectorias cambian, aunque la estadística no debería variar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLA@1 (escenarios 100-199) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Versalit RCA-1 | 128M totales / 33,8M activos | 3.072 | 0,970 | Apache-2.0 | Hugging Face (delvek/versalit-rca-1) |
| Qwen2.5-3B-Instruct (como agente, sin ajuste) | 3B | No disponible en la información | 0,000 | No disponible en la información | Hugging Face |
| Profesor scriptado (referencia, no es un LLM) | No aplica | No aplica | 0,960 | No aplica | Interno del proyecto |

La comparación con Qwen2.5-3B no es equitativa: el modelo de Qwen es genérico, está cuantizado en 4 bits y no fue ajustado al protocolo, por lo que su 0,000 refleja la falta de adaptación al scaffold, no una diferencia de calidad intrínseca. No se dispone de otros modelos comparables de la misma categoría (SLM MoE para RCA en telecom) en la información proporcionada.

## Limitaciones y advertencias

- El modelo funciona únicamente dentro de su propio simulador y scaffold ReAct; no transfiere a datos de red reales, tal como advierte explícitamente la model card.
- Los datos de entrenamiento son 100% sintéticos, generados por el simulador del proyecto, lo que limita la generalización a distribuciones de fallo no representadas.
- Precisión limitada en la identificación del elemento exacto: 0,740 en los 200 escenarios frente a 0,880 del profesor, con confusión entre células vecinas del mismo sitio en fallos de célula.
- Riesgo de alucinación no cuantificado: el modelo podría emitir hipótesis plausibles pero incorrectas cuando las observaciones de las herramientas son ambiguas o incompletas.
- Sesgos conocidos: no documentados en la información disponible.
- Limitación de idioma: solo inglés según la model card.
- Contexto reducido (3.072 tokens), adecuado para el protocolo pero insuficiente para conversaciones largas o documentos extensos.
- Decodificación muestreada (temperatura 0,3): la reproducibilidad byte a byte solo está garantizada en la misma GPU y semilla; en otro hardware las trayectorias varían.
- Licencia Apache-2.0: permite uso comercial, pero la utilidad real del modelo está acotada a su simulador, por lo que el valor comercial directo es limitado.
- El resultado frente a Qwen2.5-3B no debe interpretarse como evidencia de superioridad frente a LLM ajustados al mismo protocolo.

## Enlaces

- Hugging Face: https://huggingface.co/delvek/versalit-rca-1
- Página del modelo con explicación completa: https://versalit.ia.br/modelos/rca-1.html
