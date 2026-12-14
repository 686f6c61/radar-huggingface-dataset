# dhillonv10/epiclock

## Resumen

EpiClock es una familia de cinco modelos transformer desarrollados por dhillonv10 para estimar la edad cronológica a partir de valores beta de metilación de ADN obtenidos con arrays Illumina 450K y EPIC. El modelo trata cada CpG como un token que combina una identidad aprendida, contexto genómico (cromosoma, relación con islas CpG, clase regulatoria y posición) y su valor beta, y predice la edad mediante un reloj lineal sobre todos los CpGs más una corrección aprendida por el transformer.

La familia cubre cinco tamaños (2,1 M, 3,2 M, 6,3 M, 11,2 M y 48,0 M de parámetros) y se entrenó sobre 25.765 perfiles etiquetados con edad y 11.526 sin edad, todos auditados para excluir cáncer, otras enfermedades, cultivos celulares y cualquier solapamiento con el conjunto de test. La evaluación se realizó sobre 2.830 controles sanos de 40 estudios de ComputAge Bench nunca vistos durante el entrenamiento.

Su relevancia radica en que es un ejercicio riguroso y transparente de aplicación de arquitecturas transformer a relojes epigenéticos, con un informe que documenta abiertamente que la familia no supera a una regresión elastic net entrenada con los mismos datos y que el tamaño del modelo no aporta mejoras medibles. Es un modelo de investigación, no un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer sobre tokens de CpG (identidad + contexto genómico + valor beta) |
| Parámetros totales | 2,1 M (T), 3,2 M (S), 6,3 M (B), 11,2 M (L), 48,0 M (XL) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (subconjunto aleatorio de CpGs medidos por muestra) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo biológico, no lingüístico) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`model.pt`, checkpoints pickle) |

## Arquitectura y entrenamiento

Cada CpG se representa como un token compuesto por una identidad aprendida, contexto genómico (cromosoma, relación con islas CpG, clase regulatoria y posición) y su valor beta. Una muestra se construye como un subconjunto aleatorio de sus CpGs medidos, y las predicciones sobre varios subconjuntos se promedian. El preentrenamiento oculta el 25 % de los CpGs y los reconstruye sin etiquetas, mientras que el ajuste fino predice la edad como un reloj lineal sobre todos los CpGs (inicializado desde ridge) más una corrección aprendida por el transformer.

Los datos de entrenamiento comprenden 25.765 perfiles con edad y 11.526 sin edad sobre un panel fijo de 9.098 CpGs, procedentes de los estudios de entrenamiento de ComputAge Bench, series públicas de GEO y la colección pública MethylGPT / EWAS Data Hub. Cada perfil pasó una auditoría que excluyó cáncer, otras enfermedades, cultivos celulares, estudios compartidos con el test y copias de muestras de test. 16.508 de los perfiles etiquetados miden solo 3.709 de los 9.098 CpGs del panel.

## Capacidades

- Estimación de edad cronológica a partir de valores beta de metilación de ADN (arrays 450K y EPIC).
- Manejo de valores faltantes: el modelo admite muestras con CpGs no medidos del panel.
- Predicción robusta mediante promediado sobre subconjuntos aleatorios de CpGs.
- Reconstrucción de CpGs ocultos durante el preentrenamiento (tarea auto-supervisada).
- Cálculo de aceleración de edad (diferencia entre edad predicha y cronológica).
- No soporta tool calling, agentes, generación de texto, visión ni capacidades multilingües.

## Casos de uso

- Investigación en envejecimiento: estimar la edad epigenética de cohortes de controles sanos para estudiar la aceleración de edad como biomarcador en estudios poblacionales.
- Reanálisis de datos públicos de metilación: aplicar el modelo a series de GEO ya procesadas para obtener estimaciones de edad comparables entre estudios.
- Control de calidad en pipelines epigenéticos: usar las predicciones como referencia para detectar muestras anómalas o mal procesadas en un lote de arrays 450K/EPIC.
- Docencia y formación: ilustrar cómo se aplica una arquitectura transformer a datos ómicos tabulares con un modelo pequeño (2,1 M de parámetros) y un script de predicción sencillo.
- Reproducibilidad metodológica: servir como línea base transformer frente a relojes lineales clásicos (Horvath, Hannum, PhenoAge) en experimentos comparativos.
- Evaluación de nuevas arquitecturas: usar la familia como punto de partida para probar variantes de tokenización de CpGs o estrategias de enmascaramiento en un entorno controlado con auditoría de datos documentada.

## Benchmarks y rendimiento

Conjunto de test: 2.830 controles sanos de 40 estudios de ComputAge Bench no usados en entrenamiento (2.699 de sangre). Intervalo del 95 % por bootstrap sobre estudios completos.

| Modelo | Parámetros | Error absoluto mediano (años) | Error absoluto medio | r |
|---|---|---|---|---|
| EpiClock-T | 2,1 M | 3,49 [2,69; 5,07] | 4,85 | 0,917 |
| EpiClock-S | 3,2 M | 3,44 [2,64; 5,05] | 4,83 | 0,919 |
| EpiClock-B | 6,3 M | 3,38 [2,63; 4,94] | 4,84 | 0,917 |
| EpiClock-L | 11,2 M | 3,34 [2,57; 4,86] | 4,78 | 0,918 |
| EpiClock-XL | 48,0 M | 3,42 [2,55; 4,99] | 4,89 | 0,915 |
| Elastic net (mismos datos) | 9.098 pesos | 3,27 [2,57; 4,76] | 4,62 | 0,921 |
| Ridge (mismos datos) | 9.098 pesos | 3,56 [2,73; 5,19] | 4,89 | 0,917 |

Relojes publicados sobre las mismas muestras, restringidos al mismo panel de 9.098 CpGs:

| Reloj | Error absoluto mediano (años) |
|---|---|
| Horvath V2 (piel y sangre) | 4,18 |
| Horvath V1 (pan-tejido) | 5,37 |
| Lin | 7,57 |
| PhenoAge (83 % de sus CpGs en el panel) | 8,03 |
| Hannum | 8,38 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los cinco tamaños (el mayor, EpiClock-XL, tiene 48 M de parámetros y el repositorio completo pesa 0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: script oficial `epiclock.py` con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Error mediano (años) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EpiClock-L | Transformer | 11,2 M | 3,34 | CC BY-SA 4.0 | Hugging Face |
| Elastic net (mismos datos) | Regresión lineal | 9.098 pesos | 3,27 | No aplica | Entrenable localmente |
| Horvath V2 | Reloj epigenético clásico | No disponible | 4,18 | No disponible | Publicado |
| PhenoAge | Reloj epigenético clásico | No disponible | 8,03 | No disponible | Publicado |

## Limitaciones y advertencias

- Restringido a un panel fijo de 9.098 CpGs; no acepta CpGs fuera de ese panel.
- Entrenado y evaluado mayoritariamente en sangre y en adultos; el rendimiento en otros tejidos o en poblaciones pediátricas no está validado.
- Predice edad cronológica en personas sanas; no es un predictor de enfermedad ni de mortalidad.
- La aceleración de edad derivada de estos modelos separó pacientes de controles con una AUC de aproximadamente 0,56, similar a ridge y Horvath V2, lo que limita su utilidad como biomarcador.
- No supera a una regresión elastic net entrenada con los mismos datos (3,27 frente a 3,34 años de error mediano).
- El tamaño del modelo no produjo mejoras medibles; cada tamaño se entrenó una sola vez.
- Espera valores beta ya procesados de arrays 450K o EPIC; no incluye el preprocesamiento de datos crudos.
- Los pesos son checkpoints PyTorch guardados con pickle: deben cargarse únicamente desde este repositorio por motivos de seguridad.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obliga a compartir las obras derivadas bajo la misma licencia.
- Los datos de entrenamiento provienen de estudios públicos con términos propios; deben revisarse los términos de ComputAge Bench y de las series GEO antes de redistribuir datos derivados.
- No es un dispositivo médico ni está validado para decisiones clínicas.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico, pero el modelo puede producir estimaciones de edad poco fiables en muestras atípicas o fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dhillonv10/epiclock
- Informe completo y auditoría de datos: `report.md` en el repositorio
- Tabla de la familia: `FAMILY.md` en el repositorio
- Script de entrenamiento y predicción: `epiclock.py` en el repositorio
- ComputAge Bench (conjunto de test y parte del entrenamiento): no disponible en la información proporcionada
- MethylGPT / EWAS Data Hub (fuente de datos): no disponible en la información proporcionada
