# Eurong2/rldx2-openarm-type3k1201b

## Resumen

RLDX-2 OpenArm type3k1201b es una colección de políticas robóticas (checkpoints de ajuste fino) publicada por el usuario Eurong2 en Hugging Face. Parte del modelo base RLDX-2 (release de noviembre de 2026), construido sobre el backbone Cosmos3-Nano con 7.670 millones de parámetros, y lo especializa como política bimanual para el robot OpenArm: recibe observaciones visuales y un estado articular de 28 dimensiones, y emite comandos de articulación de 28 dimensiones en horizontes de 32 pasos a 20 Hz.

El repositorio no contiene un modelo de lenguaje al uso, sino el resultado de varios entrenamientos de imitación (behavior cloning) sobre 26.094 episodios simulados de OpenArm, organizados en tres tipos de tarea y aproximadamente 3.000 episodios por objeto. Algunas ejecuciones incorporan además 348 episodios reales de teleoperación (openarm_teleop_v3), lo que permite comparar políticas entrenadas solo en simulación frente a políticas con datos reales.

Su relevancia es práctica para el ecosistema de robótica open source: ofrece checkpoints intermedios cada 10.000 pasos (hasta 60.000), un índice de episodios reproducible y un servidor de inferencia con API HTTP documentada. El tamaño del repositorio (2.284,4 GB) refleja que se suben pesos en formato DCP distribuido de múltiples ejecuciones, sin estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-2 (backbone Cosmos3-Nano), política visomotora con VAE Wan2.2 para render; salida de acciones de 28 dimensiones |
| Parametros totales | 7.670 millones (modelo base RLDX-2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 32 pasos a 20 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico; acepta un campo `caption` de texto) |
| Licencia | no disponible |
| Formato de pesos | DCP distribuido (`.metadata` + `__*_0.distcp`); configuración en `config.yaml` |
| Dimension de estado/acción | 28 dimensiones (comandos articulares bimanuales) |
| Frecuencia de control | 20 Hz |
| Pasos de entrenamiento | 60.000 por ejecución, batch 32 |
| Episodios de entrenamiento | 26.094 simulados + 348 reales (en ejecuciones v3) |

## Arquitectura y entrenamiento

El modelo base RLDX-2 emplea el backbone Cosmos3-Nano, un transformer de 7.670 millones de parámetros orientado a generación y predicción sobre representaciones visuales, combinado con el VAE de Wan2.2 para codificar las observaciones RGB y los renders del robot. Sobre esta base se aplica un ajuste fino supervisado como política de imitación: la entrada es la imagen RGB actual (y, en algunas ejecuciones, un render del robot con el fondo en negro) junto con el estado articular de 28 dimensiones y un texto de caption; la salida es una secuencia de 32 comandos articulares a 20 Hz.

El entrenamiento se organiza en seis ejecuciones con distintas configuraciones de entrada y datos. Tres usan solo simulación (rgb only; rgb más render con la imagen RGB bloqueada para la acción; frame RGB actual más render) y tres añaden los 348 episodios de teleoperación real v3. Cada ejecución entrena 60.000 pasos con batch 32 y publica checkpoints cada 10.000 pasos, aunque no todas alcanzan el paso 60.000. No se documenta uso de RLHF, DPO ni decodificación especulativa; el pipeline es de imitación con datos simulados y, opcionalmente, reales.

## Capacidades

- Generación de comandos articulares bimanuales de 28 dimensiones en horizontes de 32 pasos a 20 Hz.
- Control visomotor a partir de imágenes RGB, con variantes que incorporan render del robot como entrada auxiliar.
- Condicionamiento por texto mediante el campo `caption` de la petición.
- Mezcla de datos simulados y reales de teleoperación en las ejecuciones v3.
- Servidor de inferencia HTTP con endpoint `POST /act` que acepta lotes de items (rgb, state, caption, render) y devuelve acciones.
- Parámetros de muestreo configurables en el servidor: `num_steps` (por defecto 4) y `guidance` (por defecto 3,0).
- Índice de episodios reproducible (`openarm_index/`) para auditar los datos de entrenamiento.

## Casos de uso

- Manipulación bimanual en simulación: desplegar los checkpoints en un simulador de OpenArm para evaluar políticas antes de pasar al robot físico, usando las ejecuciones solo-sim como línea base.
- Transferencia sim-a-real: emplear las ejecuciones "sim + real v3 teleop" en el robot físico, tal como recomienda la model card, para reducir la brecha de dominio con 348 episodios reales.
- Investigación en behavior cloning: comparar checkpoints a 10k, 20k, 30k, 40k, 50k y 60k pasos para estudiar curvas de aprendizaje y sobreajuste.
- Ablación de entradas visuales: contrastar la variante rgb only con las variantes que añaden render del robot (con la RGB bloqueada para la acción) para medir el efecto de la información cinemática.
- Integración en pipelines de robótica: conectar el servidor `policy_server_openarm.py` a un bucle de control que envíe imágenes codificadas en base64 y reciba acciones a 20 Hz.
- Reproducibilidad de experimentos: usar el índice `openarm_index/` y los `config.yaml` para reentrenar o auditar exactamente los mismos episodios.
- Evaluación de robustez ante condiciones de render: las variantes con fondo negro del render permiten probar políticas menos dependientes del aspecto visual del entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7.670 millones de parámetros, una estimación orientativa en FP16 ronda los 15-16 GB solo para pesos, más el VAE Wan2.2 y los buffers de activación.
- GPU recomendadas: no especificadas por el autor; por tamaño del backbone, GPU de datacenter tipo A100 o H100 son las opciones seguras.
- Cabe en GPU de consumo: no confirmado; previsiblemente en tarjetas de 24 GB o más (RTX 4090) en precisión reducida, aunque no hay datos oficiales.
- Opciones de despliegue: servidor propio `rj/policy_server_openarm.py` del árbol RLDX-2-VWAM; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 20 Hz, lo que fija un presupuesto de 50 ms por paso de control, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| RLDX-2 OpenArm type3k1201b | 7,67B (base) | 32 pasos a 20 Hz | no disponible | Hugging Face (repo de 2.284,4 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (políticas bimanuales basadas en Cosmos3-Nano) en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que el uso comercial no está autorizado de forma explícita.
- El repositorio pesa 2.284,4 GB y solo incluye pesos (sin estado del optimizador), lo que dificulta su descarga y despliegue en entornos con almacenamiento limitado.
- Los `config.yaml` contienen rutas de clúster; es necesario reconfigurarlas a copias locales del checkpoint base Cosmos3-Nano, el VAE Wan2.2 y `OA_INDEX`.
- Varias ejecuciones no alcanzan los 60.000 pasos (algunas se detienen en 10k, 20k, 30k o 40k), por lo que no son directamente comparables entre sí.
- El modelo está especializado en el robot OpenArm; no es un modelo de propósito general ni un LLM conversacional.
- Riesgo de sobreajuste a la simulación en las ejecuciones solo-sim; la model card recomienda las variantes v3 para el robot real.
- No se documentan sesgos, idiomas ni evaluación de alucinación, al tratarse de una política robótica.
- No hay benchmarks publicados que permitan validar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurong2/rldx2-openarm-type3k1201b
- RLDX-2-VWAM (árbol de entrenamiento e inferencia citado en la model card): no disponible como enlace directo
- Paper de RLDX-2: no disponible
- Paper de Cosmos3-Nano: no disponible
- Repositorio de Wan2.2 VAE: no disponible en la información proporcionada
