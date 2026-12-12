# Arcascope/arcasleep-xylem-adult

## Resumen

Xylem es un modelo de clasificación automática de fases del sueño desarrollado por Arcascope, diseñado para funcionar sobre datos de actigrafía de muñeca (acelerómetro triaxial) con soporte opcional de frecuencia cardíaca. Predice cuatro estados por época de 30 segundos (wake, light, deep, rem) en población adulta, y su rasgo diferencial es una arquitectura en tres etapas que separa explícitamente la detección de sueño/vigilia a lo largo de 24 horas del etalonaje interno de fases durante los periodos de sueño.

El modelo no es un transformer de lenguaje: combina un ensemble de tres boosters LightGBM para la compuerta binaria sueño/vigilia, una red convolucional temporal dilatada y causal (TCN) de tres semillas para la clasificación de fases dentro del sueño, y un decodificador Viterbi HMM de tres estados que suaviza las transiciones fisiológicas sin poder revertir una época marcada como vigilia. Todo el conjunto pesa aproximadamente 3 MB por variante y se ejecuta en CPU en menos de un segundo por noche completa, sin necesidad de espectrogramas.

Su relevancia actual radica en que iguala o supera en precisión de cuatro fases a modelos previos del mismo autor (Tree y BiDoze v0.3.0) con una huella de memoria y un coste computacional muy inferiores, lo que lo hace apto para despliegue en dispositivos de consumo y para pipelines de investigación que procesan cohortes grandes de noches de actigrafía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida en tres etapas: LightGBM binario (compuerta sueño/vigilia) + TCN dilatada residual causal (3 clases dentro del sueño) + Viterbi HMM de 3 estados |
| Parametros totales | 340.233 pesos TCN en variante `hr/`; 335.433 en variante `nohr/`; más 3 boosters LightGBM `M_sw` por variante |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Campo receptivo de 1.531 épocas (12,8 horas) en la TCN; procesa la grabación completa en O(T) |
| Tipos de cuantizacion | No disponible (pesos pequeños; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo sobre series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (TCN) y boosters LightGBM serializados |
| Tamano del repositorio | ~3,0 MB por variante (`hr/` 3,0 MB, `nohr/` 2,9 MB) |
| Entrada | Acelerómetro de muñeca (x, y, z en g) con marcas de tiempo; frecuencia cardíaca opcional (bpm) |
| Salida | Etiqueta por época de 30 s: `wake`, `light`, `deep`, `rem` |
| Poblacion objetivo | Adultos |
| Features | 92 en `hr/` (accel + HR), 67 en `nohr/` (solo accel) |

## Arquitectura y entrenamiento

Xylem implementa un pipeline determinista de tres etapas. La etapa 1 es un ensemble binario de tres semillas LightGBM (`M_sw`) sobre features de actigrafía enriquecidas (y HR opcional) que produce `p_sleep`; a continuación se aplica una compuerta de histéresis de 24 horas con `tau_enter = 0.75`, `tau_stay = 0.50`, `min_bout_epochs = 30` (15 minutos) y `max_gap_bridge_epochs = 4` (2 minutos). Las épocas fuera de los episodios de sueño detectados quedan bloqueadas como `wake` y no pueden ser reclasificadas por etapas posteriores.

La etapa 2 calcula cuatro features de historia estrictamente causales (`< t`) derivadas únicamente de la `sleep_mask` de la etapa 1: `prior_sleep_min` sobre 8 horas, `prior_sleep_2h_min`, `sleep_debt_ema` con α = 0.005 y `wake_streak_min`. Sobre ellas opera una TCN residual dilatada de tres semillas con `d_model = 64`, kernel 7, dilataciones `[1, 2, 4, 8, 16, 32, 64, 128]` y un campo receptivo de 1.531 épocas (12,8 horas), que predice `P(light, deep, rem | sleep)` para toda la grabación. La etapa 3 aplica un decodificador Viterbi HMM de tres estados con `γ = 0.25` y offsets de proporción de fases adultas, restringido al interior de cada episodio de sueño contiguo de la etapa 1.

El entrenamiento se validó con validación cruzada dejando fuera la cohorte (leave-cohort-out): los modelos se entrenaron con Weaver, SleepAccel y AAUWSS (o Wearanize+ según el experimento) y se evaluaron en cohortes no vistas. No se documentan en la información disponible el número total de tokens/épocas de entrenamiento ni detalles de RLHF/DPO (no aplicables a este dominio). La innovación principal es la separación explícita entre compuerta de 24 horas y etalonaje interno, junto con el uso de convoluciones depthwise-separable dilatadas de 1D que eliminan la necesidad de espectrogramas.

## Capacidades

- Clasificación de fases del sueño en cuatro categorías (`wake`, `light`, `deep`, `rem`) por época de 30 segundos.
- Detección de sueño/vigilia a lo largo de 24 horas mediante compuerta de histéresis dedicada.
- Funcionamiento con acelerómetro de muñeca únicamente (variante `nohr/`) o con acelerómetro más frecuencia cardíaca (variante `hr/`).
- Procesamiento de grabaciones completas en tiempo O(T) con historia causal de hasta 12,8 horas.
- Inferencia en CPU en menos de un segundo por noche, sin espectrograma.
- Robustez ante falsos positivos de sueño diurno gracias a la compuerta de histéresis (`tau_enter`/`tau_stay`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo de series temporales fisiológicas.
- Suavizado fisiológico de transiciones de fase mediante Viterbi HMM restringido a episodios de sueño.

## Casos de uso

- Monitorización del sueño en wearables de consumo: el modelo se ejecuta en CPU en menos de un segundo por noche con ~3 MB de pesos, lo que permite integrarlo en relojes o apps móviles que ya recogen acelerometría de muñeca sin enviar datos a la nube.
- Estudios epidemiológicos a gran escala: al procesar cohortes de miles de noches en O(T) y sin espectrograma, permite etalonar actigrafía histórica (por ejemplo, datos de Apple Watch o Empatica E4) con precisión de cuatro fases y κ de 0,53 en HR.
- Investigación clínica del sueño: la compuerta de 24 horas con histéresis reduce el sobrellamado de sueño diurno, útil en protocolos que requieren distinguir siestas de vigilia en registros ambulatorios.
- Triaje previo a polisomnografía: la variante `nohr/` permite estimar fases con solo acelerómetro en estudios donde no hay sensor de frecuencia cardíaca, con κ de 0,46 en cuatro fases.
- Seguimiento longitudinal de deuda de sueño: las features `sleep_debt_ema` y `prior_sleep_min` integradas en el modelo permiten derivar métricas de déficit acumulado a partir de la `sleep_mask` de la etapa 1.
- Detección de alteraciones del ritmo circadiano: la separación entre gating de 24 horas y etalonaje interno facilita analizar desplazamientos del periodo de sueño (por ejemplo, en turnos rotativos) sin que las fases internas contaminen la detección de vigilia.
- Validación de nuevos dispositivos: al estar entrenado con cohortes heterogéneas (Weaver, SleepAccel, AAUWSS, Wearanize+) y evaluado en cohortes no vistas, sirve como referencia para comparar la calidad de señal de nuevos sensores de muñeca.

## Benchmarks y rendimiento

Resultados publicados en la model card (validación dejando fuera la cohorte):

| Cohorte (held-out) | Variante | κ 4 fases | κ sueño/vigilia |
|---|---|---|---|
| Wearanize+ (90 noches, Scorer 1) | Xylem HR | 0,530 | 0,642 |
| Wearanize+ (90 noches, Scorer 1) | Xylem accel-only | 0,460 | 0,643 |
| Wearanize+ (referencia humana S2 vs S1) | — | 0,732 | 0,602 |
| SleepAccel (30 noches, continuo) | Xylem HR | 0,525 | 0,566 |
| SleepAccel (30 noches, continuo) | Xylem accel-only | 0,397 | 0,577 |
| SleepAccel (lights-out) | Xylem HR | 0,537 | no disponible |
| SENSE (13 grabaciones 24 h) | Xylem, gate por defecto | no disponible | 0,750 |
| SENSE (13 grabaciones 24 h) | Xylem, gate estricto | no disponible | 0,783 |

Comparaciones directas citadas en la model card:

| Modelo | Wearanize+ κ 4 fases (HR) | Wearanize+ κ sueño/vigilia | SleepAccel κ 4 fases (HR) |
|---|---|---|---|
| Xylem | 0,530 | 0,642 | 0,525 |
| Tree HR | 0,447 | 0,601 | 0,457 |
| BiDoze v0.3.0 (held-out) | 0,400 | 0,614 | 0,437 |
| BiDoze v0.3.0 (5-fold CV) | 0,439 | 0,636 | no disponible |

En SleepAccel, Xylem alcanza la mayor F1 de sueño (97,0%) según la model card. En SENSE, mejora el κ de sueño/vigilia a 24 horas frente a Tree (0,710) y Boosted BiDoze ×3 (0,703).

## Requisitos de hardware

- VRAM estimada: despreciable; los pesos ocupan ~3 MB por variante y la inferencia puede ejecutarse en memoria de sistema.
- GPU recomendadas: no necesarias; el modelo está diseñado para CPU. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente RAM para los boosters y la TCN.
- Opciones de despliegue: inferencia nativa en Python con LightGBM y PyTorch/ONNX para la TCN; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este dominio).
- Latencia y throughput: menos de 1 segundo por noche completa en CPU, sin espectrograma; procesamiento en O(T).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | κ 4 fases (Wearanize+ HR) | κ sueño/vigilia | Licencia |
|---|---|---|---|---|---|
| Xylem (este modelo) | ~340k pesos TCN + 3 boosters LightGBM; ~3,0 MB | 1.531 épocas (12,8 h) | 0,530 | 0,642 | MIT |
| Tree (Arcascope) | ~80–115 KB (boosters) | No disponible | 0,447 | 0,601 | No disponible en la información |
| BiDoze v0.3.0 (Arcascope) | 6,59M pesos; 26,5 MB | No disponible | 0,400 (held-out) / 0,439 (5-fold CV) | 0,614 / 0,636 | No disponible en la información |

Xylem se posiciona como el modelo por defecto del autor para etalonaje adulto, reservando Tree para casos con restricciones extremas de memoria (relojes embebidos) y superando a BiDoze en precisión de cuatro fases con una huella 8,8 veces menor y sin espectrograma.

## Limitaciones y advertencias

- Población restringida a adultos; no se documenta validez en población pediátrica ni en embarazo.
- La variante `nohr/` pierde precisión en cuatro fases (κ 0,397–0,460 frente a 0,525–0,530 con HR); usar HR cuando esté disponible.
- El rendimiento depende de la calidad de la actigrafía de muñeca; sensores mal calibrados o mal colocados degradan las métricas.
- Riesgo de sobrellamado de sueño diurno mitigado pero no eliminado por la compuerta de histéresis; la model card reporta mejoras en SENSE pero no garantiza ausencia de falsos positivos.
- Las métricas provienen de cohortes específicas (Wearanize+, SleepAccel, SENSE) y pueden no transferirse a otros dispositivos o poblaciones.
- Licencia MIT permite uso comercial, pero no se documentan garantías clínicas; no debe usarse como sustituto de diagnóstico médico.
- No se documentan sesgos demográficos (edad, sexo, etnia) en la información disponible.
- No es un modelo lingüístico: no soporta generación de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Arcascope/arcasleep-xylem-adult
- Modelo relacionado (Tree): https://huggingface.co/Arcascope/arcasleep-tree-adult-heartrate
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
