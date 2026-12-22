# dts1347/DreamTraj

## Resumen

DreamTraj es un modelo de robótica que predice una trayectoria de objeto con 6 grados de libertad (6-DoF) a partir de una única imagen RGB y una instrucción en lenguaje natural. Lo desarrolla el equipo de Tongsheng Ding y colaboradores, y se publica bajo el identificador `dts1347/DreamTraj` en Hugging Face junto con el artículo arXiv:2608.00486.

La innovación principal es que no genera vídeo: lee los latentes de un modelo de difusión imagen-a-vídeo congelado (Wan2.2-I2V-A14B) en un paso temprano de eliminación de ruido y los traduce en 13 poses de objeto. El único componente entrenado es el Reader, un transformer de flow matching de 7,1 millones de parámetros.

El repositorio contiene cinco checkpoints de validación cruzada (`reader_fold0.safetensors` a `reader_fold4.safetensors`, 174 MB en total), cada uno con los pesos del Reader y la PCA de sus características de entrada. Es relevante porque separa el coste computacional de la difusión (modelo base congelado) de la parte aprendida, que es muy pequeña y entrenable con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching (Reader) sobre latentes de un modelo de difusión imagen-a-vídeo congelado (Wan2.2-I2V-A14B) |
| Parametros totales | 7,1 M (Reader); el modelo base de difusión no se distribuye en este repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones son en lenguaje natural, sin lista de idiomas publicada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 ficheros, 174 MB en total, con pesos del Reader y PCA de las características de entrada) |

## Arquitectura y entrenamiento

DreamTraj combina dos componentes. Por un lado, un modelo de difusión imagen-a-vídeo congelado (Wan2.2-I2V-A14B) del que se extraen los latentes en un paso temprano del proceso de eliminación de ruido, sin necesidad de renderizar el vídeo completo. Por otro, el Reader, un transformer de flow matching de 7,1 millones de parámetros que transforma esas características latentes en 13 poses de objeto (trayectoria 6-DoF).

El entrenamiento se limita al Reader, ya que el modelo de difusión permanece congelado. El repositorio publica cinco checkpoints correspondientes a cinco folds de validación cruzada, lo que permite evaluar la variabilidad del modelo y hacer un ensemble. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste adicionales como RLHF o DPO. La innovación técnica destacable es precisamente el enfoque de "lectura" de latentes no renderizados, que evita la generación completa de vídeo para obtener la trayectoria.

## Capacidades

- Predicción de trayectorias de objeto 6-DoF (13 poses) a partir de una imagen RGB y una instrucción en lenguaje natural.
- Lectura de latentes de un modelo de difusión imagen-a-vídeo congelado en un paso temprano de eliminación de ruido.
- Interpretación de instrucciones en lenguaje natural para condicionar la trayectoria.
- Integración con el ecosistema PyTorch y con el código de referencia del proyecto.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión general, tool calling, agentes, modo de razonamiento ni audio.

## Casos de uso

- Manipulación robótica guiada por lenguaje: dado un objeto en una imagen de cámara y una instrucción como "coloca la taza junto a la caja", el modelo predice la trayectoria 6-DoF que el brazo robótico debe seguir, aprovechando el condicionamiento multimodal imagen-instricción.
- Planificación de agarre y aproximación: a partir de una sola vista RGB, el modelo genera las 13 poses necesarias para acercarse y manipular el objeto, útil cuando no se dispone de reconstrucción 3D explícita.
- Generación de datos de entrenamiento para políticas robóticas: las trayectorias predichas pueden servir como demostraciones sintéticas para entrenar controladores o políticas de imitación.
- Aumento de datasets de robótica: aplicar el modelo a imágenes existentes para obtener trayectorias etiquetadas y ampliar corpus de aprendizaje por imitación.
- Evaluación de instrucciones en entornos simulados: usar las trayectorias como referencia para medir la fidelidad de un planificador frente a la instrucción dada.
- Investigación en representaciones latentes de vídeo: el Reader permite estudiar qué información de movimiento contiene el modelo de difusión sin renderizar el vídeo, útil para análisis de interpretabilidad.
- Prototipado rápido de tareas pick-and-place: con una imagen y una instrucción se obtiene una trayectoria completa sin ejecutar el coste de inferencia de un modelo de vídeo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el Reader: el checkpoint pesa 174 MB en total (unos 35 MB por fold), por lo que la inferencia del Reader es muy ligera y cabe en cualquier GPU consumer.
- El cuello de botella es el modelo de difusión congelado Wan2.2-I2V-A14B, cuyos requisitos de VRAM no están detallados en la información proporcionada; por su tamaño (etiqueta A14B) se espera que requiera GPU de gama alta (A100, H100 o similar) para ejecutarse con comodidad.
- GPU recomendadas: no disponible de forma explícita. Para el Reader, cualquier GPU con PyTorch; para el pipeline completo, GPU de centro de datos.
- Cabe en GPU consumer: el Reader sí; el pipeline completo depende del modelo de difusión base, no confirmado.
- Opciones de despliegue: inferencia directa con PyTorch mediante el repositorio de código (`run_examples.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables en la misma categoría (predicción de trayectorias 6-DoF desde imagen e instrucción mediante latentes de difusión de vídeo).

## Limitaciones y advertencias

- El repositorio solo contiene el Reader; para usarlo es necesario descargar por separado los pesos del modelo de difusión Wan2.2-I2V-A14B desde el repositorio de código.
- No se documentan sesgos conocidos ni evaluación de robustez frente a dominios distintos.
- Riesgo de alucinación en trayectorias: al predecir poses a partir de latentes de difusión, no hay garantía de que la trayectoria sea físicamente factible; conviene validarla con cinemática o simulación antes de ejecutarla en un robot real.
- Limitaciones de idioma: no se especifica qué idiomas acepta el condicionamiento por instrucción.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base de difusión puede tener su propia licencia que debe revisarse por separado.
- El modelo está orientado a investigación en robótica; no se documenta soporte de producción ni métricas de fiabilidad.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dts1347/DreamTraj
- Artículo: https://arxiv.org/abs/2608.00486
- Código: https://github.com/whathappen0/DreamTraj
- Página del proyecto: https://whathappen0.github.io/DreamTraj/
