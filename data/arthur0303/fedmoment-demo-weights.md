# Arthur0303/fedmoment-demo-weights

## Resumen

`Arthur0303/fedmoment-demo-weights` es un conjunto de pesos diferenciales resultantes de aplicar entrenamiento federado con agregación FedAvg (fine-tuning completo) sobre el modelo base `AutonLab/MOMENT-1-small`, un foundation model de series temporales desarrollado por AutonLab (CMU) y presentado en ICML 2024. El repositorio lo publica el usuario Arthur0303 como material de soporte para una aplicación de demostración de aprendizaje federado jerárquico (clientes, nodos fog y servidor en la nube) con privacidad diferencial opcional.

El problema que aborda es el entrenamiento colaborativo de clasificadores de series temporales sin centralizar los datos de los clientes, usando dos dominios de sensores: reconocimiento de actividad humana (UCI HAR, 9 canales inerciales a 50 Hz, 6 clases) y electrocardiogramas de 12 derivaciones (CPSC 2018, 100 Hz, 9 clases multi-etiqueta). Cada fichero almacena únicamente los tensores modificados respecto al modelo preentrenado (79 de 80; la codificación posicional permanece intacta), por lo que no son checkpoints autónomos.

Es relevante para desarrolladores e investigadores interesados en flujos federados con garantías de privacidad (DP-SGD con ε ≤ 16, δ = 1e-5) y en cómo se degrada la precisión al añadir ruido diferencial, especialmente en ECG. El repositorio ocupa 0,6 GB e incluye cuatro variantes: HAR y CPSC, cada una con y sin privacidad diferencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para series temporales (MOMENT-1-small) con cabeza de clasificación y embeddings por canal concatenados |
| Parametros totales | no disponible (pesos FedAvg de 141,5-141,6 MB por fichero en precisión de entrenamiento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de 512 muestras (2,56 s a 50 Hz en HAR; 5,12 s a 100 Hz en CPSC) |
| Tipos de cuantizacion | no disponible (ficheros `.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de series temporales, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), pesos diferenciales respecto a `AutonLab/MOMENT-1-small` en la revisión `411e288267f82cce86296dbe4d6c8bc533cc162f` |

## Arquitectura y entrenamiento

Sobre la base del transformer MOMENT-1-small se realiza fine-tuning completo con agregación FedAvg. La cabeza de clasificación concatena embeddings por canal. La federación se organiza en tres niveles (clientes, nodos fog y servidor en la nube): 5 clientes para HAR y 10 para CPSC, ambos con 3 nodos fog, participación del 50 % de clientes por ronda, reparto no-IID de datos mediante una distribución de Dirichlet con α = 0,3, 30 rondas repartidas en 3 fases de aprendizaje continuo y 5 épocas locales por ronda. La tasa de aprendizaje es 3e-4 sin privacidad diferencial y 3e-3 con ella, seleccionada solo con datos de validación. Semilla 42.

Las variantes con privacidad aplican DP-SGD con presupuesto ε ≤ 16 y δ = 1e-5. El multiplicador de ruido es 1,71 en HAR (ε final ≈ 14,87) y 2,34 en CPSC (ε final ≈ 14,93). En HAR, la entrada son 9 canales inerciales a 50 Hz en ventanas de 2,56 s rellenadas hasta 512 muestras con máscara de entrada. En CPSC, 12 derivaciones remuestreadas a 100 Hz en ventanas de 5,12 s (512 muestras); la puntuación por clase de un registro es la media de las 3 probabilidades de ventana más altas, comparada con umbrales calibrados en validación.

## Capacidades

- Clasificación de series temporales de sensores inerciales (acelerómetro y giroscopio, 9 canales) en 6 clases de actividad humana.
- Clasificación multi-etiqueta de ECG de 12 derivaciones en 9 clases (CPSC 2018), con agregación por ventana a nivel de registro.
- Procesamiento de ventanas fijas de 512 muestras con máscara de entrada para rellenar señales más cortas.
- Entrenamiento federado con agregación FedAvg y, opcionalmente, privacidad diferencial mediante DP-SGD.
- Reconstrucción determinista del modelo completo a partir del checkpoint preentrenado y de los tensores diferenciales, con verificación por SHA-256.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Clasificación de actividad humana en un dispositivo wearable: se aplicaría el fichero `FedAvg_NO_DP_HAR_s42.pt` sobre MOMENT-1-small para etiquetar ventanas de 2,56 s de señal inercial a 50 Hz en una de las 6 clases (caminar, subir escaleras, estar de pie, etc.), reutilizando un modelo entrenado de forma federada sin mover datos del usuario.
- Demostración de privacidad diferencial en aprendizaje federado: se usaría la variante `FedAvg_DP_HAR_s42.pt` (ε ≈ 14,87) o `FedAvg_DP_CPSC_s42.pt` (ε ≈ 14,93) para comparar empíricamente la caída de precisión que introduce DP-SGD frente a los pesos sin ruido, en un entorno de investigación reproducible.
- Investigación sobre federación no-IID: al haberse entrenado con particiones Dirichlet α = 0,3, los pesos sirven como línea base para estudiar convergencia de FedAvg en clientes heterogéneos con 3 nodos fog y participación del 50 %.
- Análisis de señal de ECG para cribado preliminar: la variante CPSC clasifica registros de 12 derivaciones a 100 Hz en 9 etiquetas mediante puntuaciones por ventana de 5,12 s, aplicable a prototipos de investigación sobre arritmias (sin uso clínico).
- Reproducción de un flujo federado jerárquico en tres niveles: el repositorio permite reconstruir bit a bit el checkpoint de entrenamiento y validar las digestas de los tensores preentrenados y del modelo fusionado, útil para verificar pipelines de agregación.
- Benchmark de métodos federados alternativos: el autor indica que los pesos de LinearProbe y FedLoRA se distribuyen con la demo, de modo que los pesos FedAvg sirven como referencia de fine-tuning completo frente a esos métodos más ligeros (ventajas de detección de deriva en nodos fog o de auditoría de privacidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada fichero de pesos FedAvg ocupa entre 141,5 y 141,6 MB, por lo que el modelo fusionado (MOMENT-1-small) cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible en la documentación; por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre sería suficiente.
- Cabe en GPU consumer: sí, dado el tamaño de los pesos (141,6 MB por fichero) y que el modelo base es MOMENT-1-small.
- Opciones de despliegue: la documentación describe un flujo `uv run --group demo python demo/download_weights.py` y carga en Python con PyTorch, reconstruyendo el modelo desde `AutonLab/MOMENT-1-small` revisión `411e288267f82cce86296dbe4d6c8bc533cc162f`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Arthur0303/fedmoment-demo-weights` | Pesos FedAvg sobre MOMENT-1-small para HAR y ECG | no disponible (4 ficheros de ~141,6 MB) | Ventanas de 512 muestras | MIT | Hugging Face (0 descargas, 0 likes) |
| `AutonLab/MOMENT-1-small` | Foundation model de series temporales | no disponible | no disponible | MIT | Hugging Face, paper ICML 2024 |
| No disponible | Otros modelos comparables de clasificación federada de series temporales | - | - | - | - |

## Limitaciones y advertencias

- Los ficheros no son checkpoints autónomos: almacenan solo los tensores modificados respecto a `AutonLab/MOMENT-1-small` (79 de 80 para FedAvg; la codificación posicional no se modifica) y requieren la revisión concreta `411e288267f82cce86296dbe4d6c8bc533cc162f` para reconstruir el modelo.
- Uso exclusivamente de investigación y demostración: los modelos no son dispositivos médicos y no deben emplearse para diagnóstico.
- Entrenado con una única semilla (42) y sobre dos conjuntos de datos públicos (UCI HAR y CPSC 2018), lo que limita su generalización.
- Con privacidad diferencial la precisión cae sustancialmente, en especial en CPSC (ε ≈ 14,93 con multiplicador de ruido 2,34).
- El modelo solo clasifica series temporales en ventanas fijas de 512 muestras con las tasas de muestreo indicadas (50 Hz en HAR, 100 Hz en CPSC); no acepta texto, imagen ni otras modalidades.
- No se mencionan sesgos específicos más allá de la limitación por datasets y semilla.
- Licencia MIT en el repositorio, pero el uso de los datasets subyacentes debe cumplir sus respectivas licencias y citaciones (UCI HAR CC BY 4.0; CPSC 2018 / PhysioNet Challenge 2020).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Arthur0303/fedmoment-demo-weights
- Modelo base MOMENT-1-small: https://huggingface.co/AutonLab/MOMENT-1-small
- Paper MOMENT (ICML 2024): Goswami et al., "MOMENT: A Family of Open Time-series Foundation Models"
- Dataset UCI HAR: https://doi.org/10.24432/C54S4K
- Dataset CPSC 2018 / PhysioNet Challenge 2020: https://physionet.org/content/challenge-2020/1.0.2/
- Paper PhysioNet Challenge 2020: Perez Alday et al., Physiological Measurement, 2020, doi:10.1088/1361-6579/abc960
