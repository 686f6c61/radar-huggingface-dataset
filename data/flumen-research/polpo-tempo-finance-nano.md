# flumen-research/POLPO-Tempo-Finance-Nano

## Resumen

POLPO-Tempo Finance Nano es un modelo de predicción probabilística de series temporales financieras multivariantes desarrollado por Flumen Research (Matteo Trapasso), publicado como vista previa de investigación en versión v0.1.0. Forma parte de la familia POLPO (Probabilistic Operator Learning for Predictive Optimization) y su propósito es generar escenarios financieros conjuntos —trayectorias futuras correlacionadas para varios activos simultáneamente— a partir de historiales sincronizados, en modo zero-shot y congelado.

Su rasgo más distintivo es el tamaño extremadamente reducido: 13.964 parámetros aprendidos en el checkpoint denominado Coupling-37, lo que permite ejecutar la inferencia íntegramente en CPU sin GPU, sin integración con Transformers y sin ejecución remota de código. Está orientado a estudiar incertidumbre, pérdidas de cartera y dependencia entre activos financieros.

Es relevante porque demuestra que un modelo de forecasting probabilístico multivariante con dependencia temporal y cruzada puede entrenarse sobre datos sintéticos generados por simuladores (POLPO-Gen) y desplegarse en hardware muy modesto, con pesos en safetensors, licencia Apache 2.0 y un flujo de verificación criptográfica de checkpoints.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No especificada en detalle; modelo probabilístico de operadores para forecasting de series temporales multivariantes (checkpoint principal "Coupling-37"; existe además un loader híbrido independiente) |
| Parámetros totales | 13.964 parámetros aprendidos |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; admite historiales de al menos 32 observaciones y horizontes de 1 a 260 pasos futuros (el loader híbrido independiente exige 49 observaciones) |
| Tipos de cuantización | No disponible; inferencia en float32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos ficheros de tensores) con configuración base y verificación de digests SHA-256 |

## Arquitectura y entrenamiento

POLPO-Tempo Finance Nano se entrena sobre historiales y sus futuros conjuntos, procedentes de un simulador (POLPO-Gen) que mantiene fijo el estado oculto en el origen del pronóstico y genera nuevas perturbaciones para cada futuro. Un observador solo ve las mediciones, y como varios estados ocultos pueden explicar las mismas mediciones, el modelo debe aprender una distribución condicional desde el historial que contemple esa ambigüedad. El objetivo de entrenamiento distingue entre marginales (una variable en una fecha), dependencia temporal (entre fechas) y dependencia cruzada (entre activos): dos activos que caen juntos pueden incumplir un límite de cartera con más frecuencia que dos que se compensan, incluso con idénticas probabilidades de pérdida individual.

El checkpoint distribuido, Coupling-37, genera 13.964 parámetros. La inferencia es zero-shot y congelada: no hay ajuste fino en el flujo descrito. El muestreo acepta ruido externo opcional (`noise=(normals, uniforms)`) con normales estándar con la forma de salida y uniformes independientes por lote y extracción, lo que permite reproducibilidad exacta dado el mismo seed, formas y versiones de software. La salida tiene ejes lote, extracción, activo y horizonte, donde el primer paso futuro sigue a la última observación. El modelo admite entre 2 y 100 activos. No se documentan detalles sobre composición del dataset de entrenamiento, número de tokens, RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de escenarios financieros conjuntos multivariantes: trayectorias correlacionadas de múltiples activos con identidad de extracción preservada a lo largo del tiempo.
- Forecasting probabilístico con cuantiles: bandas centrales del 50 %, 80 % y 95 % en cada paso (sin garantías simultáneas de trayectoria).
- Dos modos de entrada: `price` (niveles estrictamente positivos) y `signed` (niveles aditivos).
- Horizontes de 1 a 260 pasos futuros y lotes de 2 a 100 activos con observaciones sincronizadas y regulares.
- Muestreo aleatorio reproducible mediante seed y ruido externo inyectable.
- Estimación de estadísticas de cartera: cuantiles de riqueza terminal, frecuencia de cruce de umbrales de pérdida y análisis de dependencia entre activos.
- Control de dependencia interno del modelo (Coupling-37 mantiene alineadas las extracciones entre activos).
- Ejecución en CPU sin Transformers, sin ejecución remota de código y con verificación de integridad de pesos por SHA-256.
- No soporta series individuales ni observaciones faltantes.

## Casos de uso

- Evaluación de riesgo de cartera: muestrear 2.048 trayectorias conjuntas de los activos de una cartera y calcular cuantiles de riqueza terminal (por ejemplo, 5 %, 50 % y 95 %) para estimar pérdidas potenciales.
- Cálculo de probabilidad de incumplimiento de límites: contar la fracción de trayectorias que cruzan por debajo de un umbral de patrimonio en algún paso del horizonte (en el ejemplo de la model card, 277 de 2.048 extracciones, un 13,53 %), útil para stress testing con pérdidas máximas por trayectoria.
- Análisis de dependencia y diversificación: comparar la frecuencia de cruce con las trayectorias correlacionadas frente a extracciones aleatorizadas entre activos (el ejemplo muestra una caída del 13,53 % al 2,64 % tras una permutación), cuantificando el efecto de la dependencia mal modelada.
- Generación de escenarios sintéticos para backtesting: producir futuros plausibles de precios positivos en modo `price` para alimentar simulaciones de estrategias sin rebalanceo ni comisiones.
- Investigación académica sobre aprendizaje de operadores probabilísticos: usar el checkpoint como referencia reproducible (seed y ruido fijados) para estudiar distribución condicional, ambigüedad de estado oculto y aprendizaje desde simuladores.
- Despliegue en entornos con recursos mínimos: inferencia en CPU de un mini-PC o servidor sin GPU para prototipos de analítica financiera offline, gracias a sus 13.964 parámetros y al formato safetensors local.
- Docencia y demostraciones: ejecutar el notebook `scenarios.ipynb` y los scripts de ejemplo para ilustrar incertidumbre y dependencia en series financieras con datos sintéticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí aporta una salida de referencia en CPU para el experimento buy-and-hold con 100.000 unidades repartidas a partes iguales entre tres activos sintéticos (sin comisiones ni rebalanceo), con horizonte de 21 pasos y 2.048 extracciones:

| Métrica | Valor de referencia (CPU) |
|---|---|
| Cuantil 5 % de riqueza terminal | 94.142,80 |
| Mediana de riqueza terminal | 100.071,43 |
| Cuantil 95 % de riqueza terminal | 105.921,36 (105.921,35 en un mini-PC) |
| Frecuencia de cruce por debajo de 95.000 | 277/2.048 (13,53 %) |
| Frecuencia tras barajar trayectorias entre activos | 2,64 % (en una permutación) |

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU. La memoria crece con extracciones × activos × pasos; con 2.048 extracciones, 3 activos y 21 pasos la salida ocupa 129.024 valores float32 (unos 0,5 MB), por lo que el consumo es despreciable incluso en configuraciones mayores.
- GPU recomendadas: no se especifica ninguna; la model card indica que la ejecución con CUDA es opcional y no fue probada en el host de CPU del autor (se instala una build de PyTorch con CUDA y se pasa `device="cuda"` al constructor, moviendo las trayectorias a CPU antes de convertirlas a NumPy).
- GPU de consumo: el modelo cabe en cualquier CPU moderna; no necesita GPU para funcionar.
- Opciones de despliegue: paquete propio `polpo_finance` instalado con pip sobre PyTorch 2.7.1 (build de CPU), NumPy y safetensors; descarga con `hf download` y extra `[hub,plots]`. No requiere Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card solo confirma que la inferencia es offline tras la instalación y que una muestra de 2.048 trayectorias de 3 activos y 21 pasos se ejecuta en CPU de referencia (con un mini-PC produciendo un cuantil 95 % casi idéntico, 105.921,35 frente a 105.921,36).

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables con sus especificaciones (parámetros, contexto, benchmarks, licencia). Los únicos artefactos relacionados citados son los propios componentes de la familia POLPO:

| Modelo | Relación | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| POLPO-Tempo Finance Nano (Coupling-37) | Clasificación principal | 13.964 | Apache 2.0 | Hub de Hugging Face, revisión v0.1.0 |
| Loader híbrido independiente | Componente alternativo, exige 49 observaciones | No disponible | Apache 2.0 (repo del modelo) | Mismo repositorio |
| POLPO-Gen | Simulador generador de datos de entrenamiento | No disponible | No disponible | GitHub flumen-research/polpo-gen |
| POLPO-Tempo | Proyecto marco | No disponible | No disponible | GitHub flumen-research/polpo-tempo |

## Limitaciones y advertencias

- Es una vista previa de investigación (v0.1.0) generada por el autor; no hay evidencia de validación en datos financieros reales más allá de los ejemplos sintéticos de la model card.
- El echo presente en el historial de ejemplo (260 filas) es sintético y de tres activos; las cifras de referencia no deben extrapolarse a mercados reales.
- No soporta series individuales ni observaciones faltantes, y requiere niveles sincronizados a intervalos regulares.
- La reproducibilidad de las extracciones con seed depende de la hardware y las versiones de software: cambiar el hardware o las versiones puede alterar los sorteos (la model card lo advierte explícitamente).
- Las bandas cuantílicas indican el 50 %, 80 % y 95 % en cada paso, pero no ofrecen garantías de trayectoria simultánea.
- Los resultados dependen de cómo se calcule la cartera: hay que preservar la identidad de extracción al computar estadísticas de portafolio; barajar trayectorias entre activos cambia radicalmente las conclusiones (del 13,53 % al 2,64 % en el ejemplo).
- Nota de la propia documentación: si los activos individuales tienen idénticas probabilidades de pérdida, dos activos que caen juntos pueden incumplir un límite de cartera más a menudo que dos que se compensan; el modelo intenta modelar esto pero el usuario debe verificarlo en su caso de uso.
- La ejecución CUDA es opcional y no probada por el autor en su host de CPU.
- Riesgo de alucinación y sesgos: no se documentan; en modelos entrenados sobre simuladores sintéticos, la fidelidad a distribuciones financieras reales es la principal incertidumbre.
- Licencia Apache 2.0: permite uso comercial, pero el estado de "vista previa de investigación" desaconseja su uso en producción sin validación adicional.
- La memoria crece con extracciones × activos × pasos; para muestreos grandes conviene reducir lotes y usar seeds distintas, lo que puede complicar la agregación estadística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flumen-research/POLPO-Tempo-Finance-Nano
- Repositorio POLPO-Gen: https://github.com/flumen-research/polpo-gen
- Repositorio POLPO-Tempo: https://github.com/flumen-research/polpo-tempo
- Documentación de formato CSV, control de dependencia y procedimiento Sterling: `examples/README.md` dentro del repositorio del modelo
- Notebook de escenarios: `scenarios.ipynb` dentro del repositorio del modelo
- Scripts de ejemplo: `example.py`, `examples/minimal.py`, `examples/forecast_csv.py`, `examples/fans.py`, `illustrations.py`, `verify.py` y directorio `tests` del repositorio del modelo
