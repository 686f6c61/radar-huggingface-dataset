# jrubiosainz/microduck-roller-d53-own-policy-bec299be

## Resumen

`microduck-roller-d53-own-policy-bec299be` es una política de control para robótica simulada publicada por el usuario `jrubiosainz` como entrada para la competición Microduck Arena 2 m Roller Sprint. No es un modelo de lenguaje ni un controlador físico: se trata de un artefacto ONNX que reproduce, sobre cinco posiciones de salida oficiales, las acciones grabadas de una política entrenada por el autor y optimizada posteriormente mediante búsqueda.

La política subyacente se entrenó por refuerzo (PPO) en una réplica exacta del simulador de la Arena, usando como punto de partida la red neuronal de `a1rb4Ck/microduck-roller-2m` (Apache-2.0). El autor indica que la política no está incluida en el fichero, ya que necesita señales de velocidad y altura que la Arena no proporciona a las entradas; el artefacto publicado se limita a reproducir lo que esa política hizo.

El resultado declarado es un tiempo medio de 0,839 s en las cinco salidas oficiales, medido dos veces con el runner 5 de la Arena bajo Linux x86_64. El interés del modelo radica en su carácter de referencia reproducible y auditada para experimentos de locomoción simulada, no en una aplicación general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de dos capas ocultas de 256 neuronas, expuesta como artefacto ONNX para recorrido por política de reproducción |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Modelo base | a1rb4Ck/microduck-roller-2m (finetune) |
| Libreria / pipeline | `microduck` / `robotics` |
| Tamano del repositorio | 0,0 GB |
| SHA-256 de la politica | `bec299beea62b85b05bb7910dff3b930d0c374017547912f751a5aee98eac32d` |

## Arquitectura y entrenamiento

La red descrita en la model card es una política compacta de dos capas ocultas de 256 unidades, entrenada mediante PPO en una copia exacta del simulador de la Arena. A diferencia de la red contenida en `microduck-roller-2m`, esta variante observa además la altura, la velocidad y la distancia. El entrenamiento se realizó en dos fases: primero se replicó el estilo de patinaje de la red original de `a1rb4Ck` y después se optimizó específicamente para velocidad.

El proceso posterior consistió en grabar las ejecuciones de la política en las cinco salidas oficiales y aplicar una búsqueda propia para reducir los tiempos, incluyendo el arranque inicial. El método de búsqueda por vecino más cercano se inspira en `a1rb4Ck/microduck-heist`, según se indica en la model card. No se documentan el número de tokens, el volumen de datos de entrenamiento ni el número de pasos de PPO, ya que no aplica a este dominio.

## Capacidades

- Control de locomoción simulada (patinaje) sobre cinco posiciones de salida oficiales de la Arena.
- Reproducción determinista de acciones grabadas mediante artefacto ONNX.
- Optimización por búsqueda para reducir el tiempo de recorrido, incluido el arranque.
- No es un controlador válido para un robot físico.
- No es un caminante general: solo está validada en las cinco salidas oficiales.
- Almacena la política completa dentro del fichero; la propia model card aclara que la arquitectura no está incluida como red ejecutable, porque requiere variables que la Arena no expone.
- Consumibles como salida de pipeline de robótica (`pipeline_tag: robotics`), con librería `microduck`.
- No dispone de tool calling, generación de texto, visión ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa en la Microduck Arena 2 m Roller Sprint: el artefacto se carga como entrada y reproduce los cinco recorridos con los tiempos declarados, permitiendo contrastar la métrica frente a otras entradas.
- Verificación de reproducción experimental: el `x86-replay-receipt.json` permite comparar tiempos y trazas en un entorno fijado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) para auditar la reproducibilidad.
- Establecimiento de una línea base de referencia: los tiempos (0,835-0,845 s; media 0,839 s) sirven como cota para comparar políticas entrenadas por PPO en el mismo simulador.
- Investigación sobre optimización posterior de trayectorias: el caso ilustra un flujo concreto de grabación de políticas y mejora por búsqueda por vecino más cercano, replicable en otros experimentos de la misma familia.
- Análisis de arquitecturas pequeñas para control: la red de dos capas de 256 neuronas con observaciones añadidas de altura, velocidad y distancia constituye un caso mínimo investigable de policy learning.
- Material didáctico sobre PPO en robótica simulada: el flujo completo (entrenar en simulador, grabar con el runner, optimizar por búsqueda) se describe de forma explícita en la model card y puede usarse como ejemplo guiado.
- Pruebas de infraestructura de runners de la Arena: al ser una entrada fija, se puede utilizar para validar la versión del runner 5 y las dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados son los tiempos de recorrido por semilla en el simulador:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0,835 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 2 | 0,840 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 3 | 0,840 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 4 | 0,845 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| 5 | 0,835 | política propia, grabada y acelerada por búsqueda, arranque incluido |
| Media | 0,839 | medida dos veces en Linux x86_64 con el runner 5 |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, por lo que el artefacto es muy pequeño y es apto para ejecución en CPU.
- GPU recomendadas: no aplica; la red es de dos capas ocultas de 256 neuronas y se ejecuta vía ONNX Runtime.
- Cabida en GPU de consumo: sí, sin restricciones relevantes; incluso en CPU se espera ejecución rápida.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4), MuJoCo 3.10.0 y numpy 2.4.1 en el runner oficial. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no publicados como cifra aparte; los tiempos de recorrido por semilla (0,835-0,845 s) son el único dato de rendimiento reportado.
- Plataforma verificada: Linux x86_64.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Tiempos declarados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jrubiosainz/microduck-roller-d53-own-policy-bec299be | Política simulada, ONNX | PPO en réplica del simulador + búsqueda | 0,835-0,845 s (media 0,839 s) | no disponible | Hugging Face |
| a1rb4Ck/microduck-roller-2m | Política simulada (modelo base) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| a1rb4Ck/microduck-heist | Política simulada | no disponible; inspira la búsqueda por vecino más cercano | no disponible | no disponible | Hugging Face |
| Otras entradas de la Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible |

Tanto `microduck-roller-2m` como `microduck-heist` se citan en la model card como referencias técnicas; no se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- La propia model card advierte de que es un modelo solo para simulación y no un controlador para un robot real.
- No es un caminante general: únicamente ha sido evaluado en las cinco salidas oficiales de la Arena.
- Replica acciones grabadas; no contiene la política ejecutable, por lo que no puede adaptarse a condiciones de la Arena que no estén representadas en esas grabaciones.
- La licencia no está declarada en el repositorio; la model card remite a `NOTICE` y afirma que las fuentes distintas de `microduck-roller-2m` no tienen licencia declarada y ninguna se relicencia. Existe un riesgo de ambigüedad legal para uso comercial hasta que el autor aclare los términos.
- Se apoya en un modelo base bajo Apache-2.0 (`a1rb4Ck/microduck-roller-2m`), pero el artefacto derivado no hereda ni declara formalmente licencia.
- Los tiempos reportados (0,839 s de media) proceden del runner 5 con dependencias concretas; no se han verificado en otras plataformas ni versiones del simulador.
- El autor pide que cualquier autor afectado abra una discusión, lo que sugiere que la cadena de derechos no está completamente cerrada.
- Sin datos sobre sesgos ni alucinaciones por no ser un modelo lingüístico, aunque la política sí puede fallar fuera de las condiciones de entrenamiento.
- El artefacto no documenta semilla de entrenamiento, número de pasos ni configuración de PPO, lo que limita la reproducibilidad del entrenamiento en origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-roller-d53-own-policy-bec299be
- Modelo base: https://huggingface.co/a1rb4Ck/microduck-roller-2m
- Referencia técnica de búsqueda: https://huggingface.co/a1rb4Ck/microduck-heist
