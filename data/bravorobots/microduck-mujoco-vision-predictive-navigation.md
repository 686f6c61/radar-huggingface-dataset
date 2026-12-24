# BravoRobots/microduck-mujoco-vision-predictive-navigation

## Resumen

MicroDuck es un conjunto de cinco redes neuronales en PyTorch desarrolladas por BravoRobots que predicen la trayectoria del torso de un robot bípedo simulado en MuJoCo durante los 0,8 segundos siguientes a un empujón lateral. El modelo consume únicamente estado propioceptivo (un vector plano de 25 valores en orden MuJoCo) y devuelve, por cada una de tres comandos de velocidad lateral (−0,14, 0 y +0,14 m/s), una puntuación de riesgo de caída y 40 desplazamientos relativos en XYZ a intervalos de 20 ms. El problema que aborda es la evaluación anticipada de estabilidad en control de locomoción bípeda antes de ejecutar un comando.

El modelo es muy pequeño: 68.820 parámetros totales según los metadatos del Hub, con dos capas SiLU de 64 unidades que alimentan 120 valores de trayectoria y un logit de caída. Se publica en formato safetensors con licencia Apache 2.0 y está orientado a investigación y experimentación en simulación, no a despliegue en hardware real. Su relevancia radica en que el paquete incluye el ejemplo de inferencia completo y una exportación verificada que coincide exactamente con el predictor original en las 40 entradas reservadas.

Es importante señalar que, pese al nombre del repositorio (que menciona "vision-predictive-navigation"), la propia model card aclara que este modelo no procesa imágenes: la demo de navegación RGB del proyecto complementario utiliza un planificador calibrado distinto. El alcance real de este artefacto es la predicción de trayectoria y riesgo de caída a partir de estado propioceptivo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (perceptrón multicapa) de 2 capas SiLU de 64 unidades; conjunto de 5 redes |
| Parametros totales | 68.820 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de vector plano de 25 valores; horizonte de predicción de 0,8 s a 20 ms por paso) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (documentación y etiquetas); el modelo no procesa lenguaje |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

Cada uno de los cinco miembros del conjunto es una red MLP con dos capas de 64 unidades y activación SiLU. La entrada es un vector plano de 25 valores en orden MuJoCo: altura de la raíz, cuaternión (wxyz), seis velocidades de articulación libre y catorce posiciones articulares. La salida por comando (tres comandos: −0,14, 0 y +0,14 m/s de velocidad lateral) es una puntuación de riesgo (media de salidas sigmoideas) y un tensor de offsets de forma (3, 40, 3) que representa posiciones XYZ relativas en el marco del mundo, en metros, a intervalos de 20 ms.

El entrenamiento emplea 160 estados iniciales simulados, con 40 para validación y 40 para test. Cada estado tiene tres ramas emparejadas (una por comando). Antes del comando se aplica una fuerza lateral de 11–21 N durante 60 ms. Los cinco miembros usan los mismos grupos de entrenamiento con inicializaciones distintas. El conjunto alcanzó 10,84 mm de error medio de trayectoria y una puntuación de Brier de 0,0311 sobre 120 ramas reservadas. La selección de comando dio 14 caídas sobre 40 estados frente a 16 con un comando fijo seleccionado en validación, con un intervalo bootstrap apareado del 95 % de −5 a +15 puntos porcentuales para la reducción, por lo que la mejora de control no es concluyente.

## Capacidades

- Predicción de trayectoria del torso a 0,8 s vista (40 pasos de 20 ms) condicionada a tres comandos de velocidad lateral.
- Estimación de riesgo de caída mediante puntuación sigmoidea por comando.
- Consumo de estado propioceptivo (posición y velocidad articular, altura y orientación de la raíz).
- Selección de comando basada en el riesgo estimado entre las tres opciones disponibles.
- Inferencia en CPU o GPU con PyTorch y safetensors, sin dependencias del simulador en tiempo de ejecución.
- No soporta tool calling, agentes, visión ni procesamiento de lenguaje; las etiquetas "vision" y "time-series-forecasting" del Hub reflejan el proyecto marco, no capacidades del modelo.

## Casos de uso

- Evaluación de política de marcha en simulación: antes de ejecutar un comando lateral en un controlador bípedo, el modelo puntúa el riesgo de caída de las tres opciones y permite descartar la más peligrosa; es adecuado por su bajo coste (68.820 parámetros) y su horizonte de 0,8 s, suficiente para reaccionar en un bucle de control.
- Investigación sobre control predictivo: el offset de trayectoria (3, 40, 3) sirve como señal de anticipación para controladores MPC o para entrenar políticas que penalicen trayectorias inestables.
- Generación de datos aumentados para entrenamiento: el conjunto puede usarse para etiquetar estados simulados con riesgo de caída y ampliar datasets de refuerzo en tareas de locomoción.
- Validación de exportaciones: el paquete incluye una comprobación de equivalencia entre el predictor original y safetensors sobre 40 entradas; sirve como plantilla de integración de modelos pequeños en pipelines de robótica.
- Prototipado rápido de bucle de percepción propioceptiva: al no depender de MuJoCo en inferencia, se integra en entornos de pruebas unitarias o simulaciones ligeras que reproduzcan el vector de 25 valores.
- Educación y demostración: el ejemplo `inference.py` con estado reservado de la semilla 1200 permite reproducir la inferencia con `pip install torch safetensors` y verificar el flujo completo en minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación son los del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Error medio de trayectoria | 10,84 mm | 120 ramas reservadas |
| Puntuación de Brier | 0,0311 | 120 ramas reservadas |
| Caídas con selección de comando | 14 / 40 estados | Frente a 16 / 40 con comando fijo |
| Intervalo bootstrap 95 % de la reducción | −5 a +15 puntos porcentuales | Mejora no concluyente |
| Equivalencia safetensors vs. original | Exacta en 40 entradas | Comprobación de exportación |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en precisión original (68.820 parámetros en float32 ocupan aproximadamente 275 KB; el repositorio declarado es de 0,0 GB).
- GPU recomendadas: cualquier GPU con PyTorch, incluidas RTX 4090, A100 o H100, si bien el modelo es tan pequeño que la GPU no es necesaria.
- Cabe en GPU de consumo y en CPU: se ejecuta en cualquier CPU moderna con PyTorch; no requiere CUDA.
- Opciones de despliegue: PyTorch con safetensors (flujo documentado en `inference.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un MLP de robótica.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos o inferior en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck (este modelo) | 68.820 | 0,8 s (40 pasos de 20 ms) | 10,84 mm error de trayectoria; Brier 0,0311 | Apache 2.0 | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Horizonte de despliegue corto (0,8 s) y distribución de marcha simulada estrecha: el modelo no generaliza a condiciones fuera de las 160 configuraciones iniciales de entrenamiento.
- El riesgo estimado no es una garantía de seguridad en hardware real; la propia model card lo advierte explícitamente.
- La mejora de control medida no es estadísticamente concluyente (intervalo bootstrap de −5 a +15 puntos porcentuales).
- El paquete excluye la geometría del robot y las políticas de marcha externas; no es un sistema completo de locomoción.
- El nombre del repositorio sugiere capacidades de visión, pero el modelo no consume imágenes; la navegación RGB pertenece a otro planificador.
- Sesgos conocidos: no disponibles más allá de la limitación de distribución simulada; no se documentan sesgos adicionales.
- Riesgo de alucinación: no aplica en el sentido de lenguaje; el riesgo relevante es el error de predicción de trayectoria (10,84 mm de media) y la calibración probabilística del riesgo.
- Restricciones de licencia: Apache 2.0 permite uso comercial del export y del ejemplo, pero los activos del simulador y las políticas de terceros están excluidos y pueden tener sus propias condiciones.
- Idiomas: solo inglés en documentación; irrelevante para la inferencia, que es numérica.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/BravoRobots/microduck-mujoco-vision-predictive-navigation
- GitHub personal: https://github.com/david2526IA/microduck-mujoco-vision-predictive-navigation
- GitHub Bravo Robots: https://github.com/Bravo-Robots/microduck-mujoco-vision-predictive-navigation
