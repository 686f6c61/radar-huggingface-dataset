# Gruzver/Kabosu-0.6M

## Resumen

Kabosu-0.6M es un encoder compacto especializado en series temporales procedentes de sistemas fisicos, desarrollado por Gruzver dentro del proyecto PhysFM. El modelo acepta como entrada un numero arbitrario de sensores y produce una representacion de 256 valores por sensor, lo que lo convierte en una herramienta de extraccion de caracteristicas para datos fisicos y roboticos.

Con 615.008 parametros, el modelo se entrena desde cero en pocos minutos sobre un portatil y, segun la model card, alcanza la primera posicion en el leaderboard CAFE con una puntuacion de 74,82, por delante de variantes mucho mayores de la familia Saturn (Saturn-20M con 74,33 y Saturn-10M con 74,08). Su relevancia radica en demostrar que un encoder de menos de un millon de parametros puede competir con modelos de decenas de millones en tareas de representacion de sistemas fisicos.

El entrenamiento se realizo exclusivamente con senales sinteticas y simulaciones de robots, sin etiquetas ni datos del benchmark CAFE, lo que refuerza el interes del resultado. Se distribuye bajo licencia Apache-2.0 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder para series temporales (detalles internos no disponibles) |
| Parametros totales | 615.008 (0,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Kabosu-0.6M es un encoder disenado para grabaciones de sistemas fisicos: recibe cualquier numero de sensores como entrada y devuelve 256 valores por sensor como representacion (feature extraction). La model card no detalla la arquitectura interna (tipo de bloque, atencion o convolucion, normalizacion), por lo que este dato figura como no disponible.

El entrenamiento se realizo desde cero en pocos minutos sobre un portatil, empleando unicamente senales sinteticas y simulaciones de robots. No se usaron etiquetas ni datos del benchmark CAFE en el proceso de entrenamiento. No se especifica el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Extraccion de caracteristicas de series temporales procedentes de sistemas fisicos.
- Entrada con un numero arbitrario de sensores, con salida de 256 valores por sensor.
- Aplicable a datos de robotica y simulaciones fisicas.
- Modelo no linguistico: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento.

## Casos de uso

- Representacion de senales de robotica: el modelo transforma lecturas de multiples sensores de un robot en vectores de 256 dimensiones por sensor, utiles como entrada para politicas de control o clasificadores aguas abajo.
- Deteccion de anomalias en sistemas fisicos: al extraer caracteristicas compactas de grabaciones de sensores, se pueden entrenar detectores ligeros que identifiquen comportamientos anomalos en maquinaria o instalaciones.
- Clasificacion de regimenes dinamicos: las representaciones por sensor permiten distinguir estados operativos (arranque, regimen estable, fallo) en sistemas mecanicos o termicos.
- Preentrenamiento de modelos aguas abajo: al ser un encoder ligero y de codigo abierto, sirve como base congelada para tareas de prediccion o control con pocos datos etiquetados.
- Prototipado en portatil: su tamano de 0,6M parametros y su entrenamiento en minutos permiten iterar rapidamente en experimentos de investigacion sin GPU dedicada.
- Benchmarking de representaciones fisicas: sirve como referencia reproducible en el leaderboard CAFE para comparar metodos de extraccion de caracteristicas en sistemas fisicos.
- Simulacion y gemelos digitales: las caracteristicas extraidas pueden alimentar modelos de simulacion o gemelos digitales que requieran resumenes compactos de sensores.

## Benchmarks y rendimiento

La model card proporciona resultados en el benchmark CAFE:

| Modelo | Parametros | Puntuacion CAFE |
|---|---:|---:|
| Kabosu-0.6M | 0,6M | 74,82 |
| Saturn-20M | 20,8M | 74,33 |
| Saturn-10M | 10,6M | 74,08 |
| Saturn-1M | 1,0M | 73,37 |

Segun la model card, Kabosu-0.6M ocupaba la primera posicion del leaderboard CAFE a 20 de diciembre de 2026, con verificacion mediante pull request en el repositorio de CAFE. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado el tamano de 615.008 parametros (aproximadamente 2,5 MB en float32 y 1,2 MB en float16).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: no se especifican frameworks en la informacion disponible; el repositorio PhysFM incluye un script `example.py` y dependencias en `requirements.txt`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CAFE | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Kabosu-0.6M | 0,6M | no disponible | 74,82 | Apache-2.0 | Hugging Face y GitHub (PhysFM) |
| Saturn-20M | 20,8M | no disponible | 74,33 | no disponible | no disponible |
| Saturn-10M | 10,6M | no disponible | 74,08 | no disponible | no disponible |
| Saturn-1M | 1,0M | no disponible | 73,37 | no disponible | no disponible |

Kabosu-0.6M supera a las tres variantes de Saturn en puntuacion CAFE con un numero de parametros entre 1,6 y 34 veces menor. No se dispone de informacion sobre la licencia ni la disponibilidad de los modelos Saturn en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse solo con senales sinteticas y simulaciones de robots, puede no generalizar bien a datos fisicos reales con ruido o condiciones no representadas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero las representaciones extraidas pueden ser poco fiables fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. No se especifica la longitud maxima de las series temporales de entrada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias.
- Caveats para produccion: el modelo es muy reciente (creado en diciembre de 2026), con solo 39 descargas y 1 like en el Hub; la documentacion tecnica completa remite a un repositorio externo. No se detallan la arquitectura interna ni los requisitos de inferencia, lo que dificulta su integracion en produccion sin revisar el codigo del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Gruzver/Kabosu-0.6M
- Repositorio PhysFM: https://github.com/Gruzver/PhysFM
- Model card completa: https://github.com/Gruzver/PhysFM/tree/kabosu-0.6M-v1/kabosu-0.6M
- Repositorio CAFE: https://github.com/Forgis-Labs/CAFE
- Leaderboard CAFE: https://huggingface.co/spaces/Forgis/CAFE-leaderboard
- Pull request de verificacion: https://github.com/Forgis-Labs/CAFE/pull/9
