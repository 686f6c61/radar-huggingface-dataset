# LonghaoWang/CAS-Canglong-SST

## Resumen
CAS-Canglong 0.25° V2.6 es un sistema de predicción climática acoplado océano-atmósfera desarrollado por LonghaoWang (publicado en Advanced Science, 2026) que predice la temperatura superficial del mar (SST) global y el fenómeno ENSO con hasta 16 meses de horizonte temporal. A diferencia de los modelos genéricos de lenguaje, se trata de un modelo de series temporales especializado en ciencias de la Tierra, entrenado sobre datos ERA5 y con una resolución espacial nativa de 0,25° (rejilla de 721 × 1440).

El modelo parte de 16 meses de observaciones de 8 variables ERA5 (SST, MSLP, SLHF, U10, V10, Z500, Z850 y SSR) y genera predicciones mensuales deterministas y un ensemble de 32 miembros con dependencia del flujo. Su arquitectura combina un backbone neuronal transformer con operadores acoplados Dual-Branch Pareto CS-LIM V4 y bases de covarianza calibradas para el ensemble. La relevancia actual radica en que supera a sistemas operativos internacionales (CMA, ECMWF, UKMO, BoM, NMME) en métricas como TCC global y Niño 3.4, con verificación estrictamente fuera de muestra hasta 2026.

El paquete completo (pesos, climatología causal 1959-2009, detector de mes calendario y operadores acoplados) se distribuye en un único archivo `.tar.gz` de aproximadamente 273 MB, lo que facilita su despliegue reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con operadores acoplados Dual-Branch Pareto CS-LIM V4 y ensemble de 32 miembros |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 meses de entrada (8 variables ERA5) para predicción de 1 a 16 meses |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico de series temporales, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | `.tar.gz` con checkpoint PyTorch (`weights_only=True`) |
| Resolucion espacial | 0,25° nativa (rejilla 721 × 1440) |
| Pipeline | time-series-forecasting |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento
El sistema se basa en un backbone transformer que procesa secuencias de 16 meses de 8 variables ERA5 a resolución nativa de 0,25°. Sobre ese backbone se aplican operadores acoplados océano-atmósfera denominados Dual-Branch Pareto CS-LIM V4, que modelan la interacción entre ambas componentes. El ensemble de 32 miembros utiliza bases de covarianza de perturbación calibradas con dependencia del flujo, lo que permite cuantificar la incertidumbre de forma dinámica.

El entrenamiento se realizó exclusivamente con datos de 1959-01 a 2009-08 (train) y se ajustó en validación de 2009-09 a 2016-04, garantizando cero fuga de información. Los conjuntos de test (2016-05 a 2022-12, 80 meses) y test ciego futuro (2023-01 a 2026-09, 45 meses) se mantuvieron estrictamente intactos. No se especifica en la información disponible el número total de tokens ni la composición detallada del dataset más allá de las variables ERA5 mencionadas, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades
- Predicción global de SST mensual a resolución nativa de 0,25° con horizonte de 1 a 16 meses.
- Predicción específica de índices ENSO (Niño 3.4) y de regiones climáticas (WP, PDO, AO, SIO, SPO, SAO).
- Generación de ensemble determinista y de 32 miembros con dependencia del flujo para cuantificación de incertidumbre.
- Detección exacta de mes calendario integrada en el paquete.
- Climatología causal 1959-2009 embebida para cálculo de anomalías.
- Operadores acoplados océano-atmósfera para modelar interacciones entre variables.
- No soporta tool calling, agentes ni capacidades multilingües por su naturaleza numérica.

## Casos de uso
- Predicción operativa de ENSO: el modelo genera plumas de predicción de Niño 3.4 a 9 estaciones (S1-S9) con intervalos de confianza del 90 %, útil para agencias meteorológicas que emiten boletines estacionales.
- Gestión de riesgos agrícolas: con predicciones de SST a 16 meses, los planificadores agrícolas pueden anticipar sequías o excesos de precipitación asociados a fases de El Niño o La Niña.
- Planificación energética estacional: las predicciones de SST y variables atmosféricas a 6-16 meses permiten estimar demanda de calefacción/refrigeración y disponibilidad de recursos renovables.
- Investigación climática y validación de modelos: el paquete incluye climatología causal y operadores acoplados que sirven como referencia para comparar otros modelos de predicción estacional.
- Monitorización de eventos extremos: el ensemble de 32 miembros permite estimar la probabilidad de eventos de SST extremas (por ejemplo, el pico de +3,24 °C previsto para diciembre de 2026).
- Servicios de asesoramiento marino: la resolución de 0,25° permite generar predicciones regionales para pesca, navegación y acuicultura con horizonte de hasta 16 meses.
- Integración en pipelines de investigación: al ser un checkpoint PyTorch autocontenido con licencia MIT, puede integrarse en flujos de trabajo de ciencia de datos climáticos sin dependencias externas complejas.

## Benchmarks y rendimiento
Los resultados publicados en la model card muestran comparativas frente a sistemas operativos externos (2016-2022, emparejados):

| Sistema externo | V2.6 TCC global L1/L2 | Ref TCC global L1/L2 | V2.6 Niño 3.4 TCC L1/L2 | Ref Niño 3.4 TCC L1/L2 | V2.6 ARMSE global (°C) | Ref ARMSE global (°C) |
|---|---:|---:|---:|---:|---:|---:|
| CMA | 0,676 / 0,424 | 0,548 / 0,279 | 0,855 / 0,792 | 0,737 / 0,541 | 0,373 / 0,463 | 0,511 / 0,679 |
| ECMWF | 0,676 / 0,424 | 0,732 / 0,488 | 0,855 / 0,792 | 0,893 / 0,786 | 0,373 / 0,463 | 0,395 / 0,529 |
| UKMO | 0,676 / 0,424 | 0,707 / 0,425 | 0,855 / 0,792 | 0,925 / 0,851 | 0,373 / 0,463 | 0,645 / 0,787 |
| BoM | 0,677 / 0,426 | 0,637 / 0,438 | 0,859 / 0,797 | 0,896 / 0,766 | 0,371 / 0,460 | 0,827 / 0,882 |
| NMME | 44/44 victorias | — | 44/44 victorias | — | 44/44 victorias | — |

Resultados en las 8 regiones del paper (TCC L1-3):

| Split | Global | Niño 3.4 | WP | PDO | AO | SIO | SPO | SAO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Test 1 (2016-2022) | 0,4822 | 0,8413 | 0,5564 | 0,4572 | 0,4201 | 0,4365 | 0,5010 | 0,5061 |
| Test 2 ciego (2023-2026) L1-3 | 0,5040 | 0,9429 | 0,6375 | 0,4436 | 0,3511 | 0,4373 | 0,5408 | 0,4431 |
| Test 2 ciego L7-16 | 0,1874 | 0,6728 | 0,3157 | 0,2503 | 0,2548 | 0,1179 | 0,2064 | 0,0364 |

En las 37 plumas oficiales IRI ENSO (2016-2026, S1-S9), el modelo supera la media estadística IRI 9/9 en RMSE y ratio de amplitud, y supera la media dinámica IRI en S8-S9 en TCC y RMSE.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 273 MB, pero no se detalla el consumo de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si cabe en RTX 4090 u otras.
- Opciones de despliegue: el paquete es un `.tar.gz` autocontenido con pesos PyTorch (`weights_only=True`), por lo que se carga directamente con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información detallada sobre modelos comparables de la misma categoría (predicción de SST/ENSO con resolución 0,25° y horizonte de 16 meses) más allá de las referencias a sistemas operativos (CMA, ECMWF, UKMO, BoM, NMME) incluidas en los benchmarks. No se dispone de datos de parámetros, contexto o licencia de esos sistemas para una comparativa estructurada.

## Limitaciones y advertencias
- El modelo está especializado exclusivamente en predicción de SST y variables atmosféricas ERA5; no es un modelo de lenguaje ni soporta tareas generales.
- Los resultados de test ciego muestran degradación significativa a horizontes largos (L7-16): TCC global de 0,1874 y valores muy bajos en SAO (0,0364), lo que limita su fiabilidad más allá de 6 meses en algunas regiones.
- La calibración del ensemble y las bases de covarianza se ajustaron con datos hasta 2016; su comportamiento en regímenes climáticos no observados no está garantizado.
- Aunque la licencia es MIT, no se especifican restricciones adicionales de uso comercial; se recomienda verificar el archivo LICENSE del repositorio.
- El modelo requiere datos de entrada ERA5 de los 16 meses previos con las 8 variables especificadas; no se documentan mecanismos de imputación para datos faltantes.
- La model card advierte de que versiones anteriores (1° Round 5) sufrieron colapso rápido de ENSO y calibración in-sample; esta versión V2.6 corrige esos problemas, pero no se detallan los rangos de incertidumbre fuera de las plumas IRI.

## Enlaces
- Hugging Face: https://huggingface.co/LonghaoWang/CAS-Canglong-SST
- Paper (Advanced Science, 2026): https://doi.org/10.1002/advs.78271
- Live Space: https://huggingface.co/spaces/LonghaoWang/CAS-Canglong
- GitHub: https://github.com/GISWLH/CAS-Canglong
- Documentación WeatherAI: https://github.com/GISWLH/WeatherAI/blob/main/docs/models/canglong.md
- Portal: https://canglong.earth
