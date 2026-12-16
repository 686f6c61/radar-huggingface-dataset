# MintonTian/DispSAC

## Resumen

DispSAC es un modelo de aprendizaje por refuerzo profundo (deep reinforcement learning) desarrollado por MintonTian (Mingteng Tian) para la inversión de ondas superficiales sísmicas (surface-wave inversion). No es un modelo de lenguaje: se trata de una política entrenada con el algoritmo Soft Actor-Critic (SAC) off-policy que aprende a predecir perfiles de velocidad de onda S (Vs) a partir de observaciones de curvas de dispersión. El repositorio incluye dos políticas preentrenadas, `template_1` (sin penalización en la recompensa) y `template_2` (con penalización en la recompensa), junto con el código de inferencia en Python.

El modelo resuelve un problema clásico de la geofísica de exploración: la inversión de dispersión de ondas superficiales es un problema inverso no lineal y mal condicionado, con múltiples mínimos locales. DispSAC lo aborda formulándolo como un proceso de decisión de Markov, donde un agente SAC explora el espacio de modelos y converge hacia perfiles Vs consistentes con las observaciones. Según la model card, con `template_2` la mayoría de inicializaciones aleatorias de Vs convergen en menos de 20 pasos de simulación forward, lo que amplía notablemente la capacidad exploratoria de la política aprendida.

El repositorio tiene un tamaño de 0.0 GB según los metadatos de Hugging Face, no registra descargas ni likes, y se publica bajo licencia MIT. La información disponible sobre arquitectura concreta, número de parámetros y datos de entrenamiento es muy limitada en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo profundo (Soft Actor-Critic, off-policy); arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene una carpeta `model` con dos modelos preentrenados; formato de fichero no especificado) |

## Arquitectura y entrenamiento

DispSAC emplea el algoritmo Soft Actor-Critic (SAC), un método de aprendizaje por refuerzo off-policy basado en maximización de entropía. El agente aprende una política estocástica que interactúa con un entorno de simulación de ondas superficiales: en cada paso, la política propone un modelo de velocidad de onda S (Vs) y recibe una recompensa basada en el ajuste (misfit) entre la curva de dispersión observada y la simulada. La model card no detalla la arquitectura exacta de las redes (actor y críticos), el número de parámetros, el número de tokens de entrenamiento (no aplica) ni la composición del dataset de entrenamiento.

Se proporcionan dos variantes preentrenadas: `template_1`, entrenada sin penalización en la recompensa, y `template_2`, entrenada con penalización. La penalización introduce restricciones adicionales basadas en las observaciones de dispersión, lo que según el autor guía al modelo hacia predicciones más consistentes. En las pruebas del autor, `template_2` muestra un rendimiento más consistente y permite que la mayoría de inicializaciones aleatorias de Vs converjan en menos de 20 pasos de simulación forward. No se incluye un modelo entrenado con regularización de Vs; el autor indica que puede incorporarse un término de regularización a la función de recompensa durante el entrenamiento. El código de entrenamiento está disponible en el repositorio de GitHub del autor.

## Capacidades

- Inversión de ondas superficiales: estima perfiles de velocidad de onda S (Vs) a partir de observaciones de curvas de dispersión.
- Exploración guiada por política: la política SAC aprendida propone modelos de Vs de forma iterativa, con convergencia en menos de 20 pasos de simulación forward en la mayoría de inicializaciones aleatorias (con `template_2`).
- Mecanismo de adaptación de covarianza: el código de inferencia incluye un mecanismo que se activa cuando el 50 % de las trayectorias no alcanzan el umbral de misfit, estrechando gradualmente las regiones de búsqueda en el espacio de modelos.
- Variante con penalización: `template_2` incorpora restricciones basadas en las observaciones de dispersión para mejorar la consistencia.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Inversión de dispersión en exploración geotécnica: el modelo puede integrarse en flujos de caracterización de subsuelo a partir de curvas de dispersión de ondas superficiales, usando `template_2` para obtener perfiles Vs consistentes en menos de 20 pasos de simulación forward.
- Caracterización de emplazamientos para ingeniería civil: estimación de perfiles de velocidad de onda S en estudios de respuesta sísmica de emplazamientos, donde la convergencia rápida reduce el coste computacional frente a métodos de inversión iterativa clásicos.
- Investigación en inversión geofísica: como política de referencia para comparar estrategias de inversión basadas en RL frente a métodos deterministas o estocásticos tradicionales.
- Exploración de espacio de modelos: el mecanismo de adaptación de covarianza del código de inferencia permite explorar regiones del espacio de modelos cuando las trayectorias iniciales no alcanzan el umbral de misfit.
- Desarrollo de variantes con regularización: el autor indica que puede añadirse un término de regularización de Vs a la recompensa durante el entrenamiento, lo que permite adaptar el modelo a requisitos específicos de suavidad o restricciones geológicas.
- Docencia y reproducción de resultados: el repositorio incluye código de inferencia y entrenamiento (GitHub), adecuado para reproducir el experimento del artículo y estudiar la aplicación de SAC a problemas inversos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta que, con `template_2`, la mayoría de inicializaciones aleatorias de Vs convergen en menos de 20 pasos de simulación forward, y que `template_2` muestra un rendimiento más consistente que `template_1` en las pruebas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de los pesos no se especifica en la model card).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el repositorio ocupa 0.0 GB según los metadatos, pero el tamaño real de los ficheros de modelo no se detalla.
- Opciones de despliegue: inferencia mediante el código Python incluido en la carpeta `Inference` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; la model card menciona convergencia en menos de 20 pasos de simulación forward con `template_2`, pero no reporta tiempos por paso ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (inversión de ondas superficiales mediante aprendizaje por refuerzo) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos de lenguaje; en cambio, existe riesgo de convergencia a mínimos locales o perfiles Vs inconsistentes cuando las trayectorias no alcanzan el umbral de misfit, motivo por el que se incluye el mecanismo de adaptación de covarianza.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje).
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía.
- Caveats para producción: el modelo no incluye una variante entrenada con regularización de Vs; si se necesita, debe incorporarse un término de regularización a la recompensa durante el entrenamiento. El autor recomienda `template_2` sobre `template_1` por su mayor consistencia. El mecanismo de adaptación de covarianza solo se activa cuando el 50 % de las trayectorias fallan el umbral de misfit y, según el autor, en la mayoría de casos no es necesario con `template_2`. No se especifican requisitos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MintonTian/DispSAC
- Preprint (EarthArXiv): https://eartharxiv.org/repository/view/15137/
- Código de entrenamiento (GitHub): https://github.com/MingtengTian/DispSAC.git
- DOI del repositorio: doi:10.57967/hf/11797
- Contacto del autor: 12432250@mail.sustech.edu.cn / 2011581722tmt@gmail.com
