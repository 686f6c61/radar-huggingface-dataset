# DenRakEiw/microduck-quacktum-leap-rollers-v14-own-policy-0839

## Resumen

`microduck-quacktum-leap-rollers-v14-own-policy-0839` es una política de control para el robot microduck de Pollen Robotics, orientada a desplazamiento sobre ruedas (*rollers*). Lo publica el usuario DenRakEiw y se presenta como una entrada de competición en una arena simulada: no es un modelo de lenguaje, sino una red neuronal de política (61 dimensiones de observación, 14 acciones, 50 Hz) exportada a ONNX para cargarse en un slot de política del robot.

Es un *fine-tune* de `a1rb4Ck/microduck-roller-2m`. La red tiene capas ocultas de 384 y 256 neuronas y recibe, además de la observación estándar, velocidad, altura, distancia y giro de rueda. Primero aprendió a rodar imitando la red de marcha del modelo base (solo esa red actúa como profesora, no las tablas grabadas del archivo), y después se optimizó para velocidad con PPO en una copia GPU de la física de la arena. Las cinco trayectorias oficiales se grabaron y aceleraron con una búsqueda propia.

Su relevancia es acotada pero clara: es un ejemplo reproducible de cómo una política pequeña de RL puede empaquetarse en ONNX con normalizador incorporado y desplegarse vía `robotctl`, además de servir como política profesora para otros entrenamientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (política de RL) con capas ocultas de 384 y 256 neuronas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política reactiva a 50 Hz, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible en los metadatos; la model card impone una regla informal de atribución ("DenRakEiw's Unpaid Intern") si se editan sus trayectorias grabadas |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

Datos adicionales: 61 dimensiones de observación, 14 acciones, frecuencia de 50 Hz, política perpetua (se ejecuta hasta recibir orden contraria). Tamaño del repositorio informado: 0,0 GB, lo que indica que los pesos entrenados no se almacenan completos en este archivo.

## Arquitectura y entrenamiento

La política es una red pequeña con dos capas ocultas (384 y 256) que produce 14 acciones a 50 Hz a partir de 61 entradas. A diferencia de la red base, consume cuatro señales adicionales: velocidad, altura, distancia y giro de rueda. El entrenamiento tiene dos fases: una imitación inicial de la red de marcha incluida en `a1rb4Ck/microduck-roller-2m` (únicamente esa red, sin usar las tablas grabadas del archivo) y un ajuste posterior con PPO en un entorno GPU que replica la física de la Arena.

Como señal de referencia de ritmo (distancia sobre tiempo) se usó primero la entrada `quacktum-leap-rollers-v1-0883` y después `jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8`; en ninguno de los dos casos se reutilizan acciones grabadas. Las cinco ejecuciones oficiales se grabaron y se optimizaron después mediante una búsqueda propia. El repositorio de entrenamiento es `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un *checkout* con cambios sin confirmar. El código se escribió con agentes de IA.

Un detalle crítico: **la red entrenada no está en este archivo**. La arena no proporciona velocidad, altura y distancia, de modo que el archivo reproduce las cinco trayectorias grabadas reconocidas por la pose de inicio. Para cualquier otra pose de inicio se activa una red de marcha más antigua del autor, no entrenada sobre ruedas.

## Capacidades

- Generación de trayectorias de locomoción sobre ruedas a 50 Hz: política perpetua que se ejecuta hasta que se le indique lo contrario.
- Reconocimiento implícito de la pose de inicio para seleccionar una de las cinco trayectorias grabadas.
- Observación ampliada con velocidad, altura, distancia y giro de rueda durante el entrenamiento.
- Normalización de observaciones incorporada en `policy.onnx`: se le pasan observaciones en bruto.
- Carga directa en robot mediante `robotctl policy load <slot>` y manifiesto conforme al esquema 2.
- Uso como profesora para entrenar otras políticas ("no strings attached").
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- **Despliegue en el robot microduck sobre ruedas**: cargar el modelo en un slot con `robotctl policy load` para ejecutar un patrón de marcha continuo sobre rollers a 50 Hz.
- **Entrada en la arena de simulación**: las cinco trayectorias grabadas corresponden a las cinco salidas oficiales, por lo que el archivo sirve para presentar una entrada reproducible (marca de 0,839 s).
- **Entrenamiento por imitación de nuevas políticas**: usar la red del autor como profesora en `microduck_rl` para inicializar una política propia con observaciones ampliadas.
- **Base para ajuste fino con RL**: partir de esta política y aplicar PPO en la réplica GPU de la física de la arena para optimizar velocidad o estabilidad.
- **Investigación sobre observaciones aumentadas**: comparar el efecto de incluir velocidad, altura, distancia y giro de rueda frente a las 61 observaciones estándar.
- **Estudio de selección de política por pose de inicio**: analizar el mecanismo de conmutación entre la red de ruedas y la red de marcha heredada cuando la pose no coincide.
- **Integración en el ecosistema de manifiestos de microduck**: validar herramientas que consumen `manifest.json` del esquema 2 y exportaciones ONNX con normalizador embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento reportado es el tiempo de entrada en la Arena: 0,839 s. No se detallan métricas de episodio, recompensa ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible. La red es muy pequeña (capas de 384 y 256 neuronas, 61 entradas, 14 salidas), por lo que la inferencia en CPU es previsiblemente viable, aunque no hay cifras publicadas.
- GPU recomendadas: no disponible. No se especifican requisitos; el entrenamiento se realizó en GPU por la réplica física, no por el tamaño de la red.
- Encaje en GPU de consumo: previsiblemente sí en cualquier GPU actual e incluso en CPU, sin datos confirmados.
- Opciones de despliegue: exportación ONNX (`policy.onnx`) con normalizador incorporado y manifiesto `manifest.json`; carga en robot con `robotctl policy load <slot>` y entrenamiento con `pollen-robotics/microduck_rl`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible; el ciclo nominal es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observación | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-rollers-v14-own-policy-0839 | Política RL rollers (ONNX) | 61 obs. + velocidad, altura, distancia y giro de rueda; 14 acciones a 50 Hz | 0,839 s en Arena | no disponible | pública en Hugging Face |
| a1rb4Ck/microduck-roller-2m (base) | Política RL rollers | 61 obs. estándar | no disponible | no disponible | pública en Hugging Face |
| quacktum-leap-rollers-v1-0883 | Política RL rollers | no disponible | 0,883 s en Arena | no disponible | no disponible |
| jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8 | Política RL rollers | no disponible | no disponible | no disponible | pública en Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: la model card indica explícitamente que no es para un robot real.
- Los pesos entrenados no se incluyen en el archivo; el modelo replica cinco trayectorias grabadas y depende de la pose de inicio para reconocerlas.
- Desde cualquier otra pose de inicio se activa una red de marcha heredada no entrenada sobre ruedas, con comportamiento no caracterizado en rollers.
- Cadena de dependencias: imitación de la red de `a1rb4Ck/microduck-roller-2m` y referencias de ritmo de entradas de terceros (v1-0883 y d69-own-policy); la primera referencia incluía a su vez ejecuciones de jrubiosainz, rumezhak, GinDuck y alinalabaz.
- Licencia no declarada en los metadatos: no hay autorización formal explícita para uso comercial; la regla de atribución ("DenRakEiw's Unpaid Intern") es una condición de honor, no una licencia jurídica.
- Repositorio de tamaño 0,0 GB y sin descargas ni likes: es un artefacto recién publicado, de soporte y validación limitados.
- Entrenado y exportado desde un *checkout* con cambios sin confirmar (commit `6c0b5d452`), lo que dificulta reproducir exactamente el resultado.
- Código escrito con agentes de IA, sin auditoría externa documentada.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v14-own-policy-0839
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Entrada previa citada: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-rollers-v1-0883
- Política de referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-roller-d69-own-policy-4e8c00c8
- Repositorio del robot: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); documentación del manifiesto en `docs/policy-manifest.md` del repositorio del daemon.
