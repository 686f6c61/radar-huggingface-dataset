# aerialuamanon/from-maneuvers-to-arrival-weights

## Resumen

From Maneuvers to Arrival es el conjunto de pesos asociado al articulo "From Maneuvers to Arrival: Refining Aerial Vision-Language Navigation with Demonstration Geometry", actualmente en revision. Lo publica el usuario aerialuamanon y contiene un sistema completo para navegacion aerea basada en vision e instrucciones en lenguaje natural: una politica condicionada por fase (el checkpoint principal) y una cabeza de llegada que decide cuando el dron ha alcanzado el destino.

La politica se construye sobre IPEC-COMMUNITY/openfly-agent-7b, un modelo vision-lenguaje-accion de 7.000 millones de parametros derivado de OpenVLA/Prismatic (DINOv2 + SigLIP + Llama 2), y se afina con GRPO (Group Relative Policy Optimization) bajo una funcion de utilidad de accion condicionada por fase. El resultado es un checkpoint de 27,2 GB en float32 que incluye el backbone del modelo de lenguaje y el proyector, mientras que el backbone visual congelado y el tokenizador se cargan desde la release original.

El interes practico esta en que separa la navegacion en dos piezas evaluables: una politica que genera maniobras y una cabeza ligera (19,2 millones de parametros) que detecta la llegada con una compuerta temporal. Es un material de investigacion reproducible (hashes SHA-256, manifiesto de tamanos, script de descarga verificado) mas que un modelo listo para produccion, y su licencia hereda las restricciones upstream, incluida la Llama 2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de OpenVLA/Prismatic: DINOv2 + SigLIP como backbone visual congelado, Llama 2 como backbone de lenguaje, mas proyector y cabeza de llegada |
| Parametros totales | No disponible con exactitud; el modelo base es de 7.000 millones de parametros; la cabeza de llegada tiene 19,2 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | No disponibles |
| Licencia | other (mixed-upstream); hereda MIT de OpenFly-Platform y Llama 2 Community License |
| Formato de pesos | PyTorch: `model.pt` (checkpoint con clave `model` que contiene los state dicts `llm_backbone` y `projector`) y `pytorch_model.bin` para la cabeza de llegada |

## Arquitectura y entrenamiento

La politica es un VLA de tipo OpenVLA: un backbone visual congelado (DINOv2 y SigLIP) que alimenta, a traves de un proyector, un backbone de lenguaje Llama 2 de 7.000 millones de parametros que emite acciones discretizadas. El checkpoint publicado contiene solo el backbone de lenguaje y el proyector en float32; el backbone visual y el tokenizador no se duplican y se cargan desde la release upstream OpenFly-Agent-7B. La cabeza de llegada es una red pequena (19,2 millones de parametros) que opera sobre caracteristicas congeladas de la politica y produce una senal sigmoide de llegada con parametros de radio de objetivo de 20 m, radio de aproximacion de 35 m y beta 0,25.

El entrenamiento parte de OpenFly-Agent-7B y aplica GRPO bajo una utilidad de accion condicionada por fase, lo que constituye la aportacion central del articulo: refinar la navegacion aerea usando la geometria de las demostraciones. El articulo incluye ablaciones de politica (Terminal-r1, sin ruta, sin sonda y SFT continuado) empaquetadas con el mismo formato y hashes en `manifest.json`, aunque no se alojan durante el periodo de revision. Los escenarios de simulacion y los datos de entrenamiento provienen del dataset OpenFly. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Navegacion aerea guiada por instrucciones en lenguaje natural (vision-language-navigation) en entornos simulados.
- Generacion de acciones y maniobras de vuelo en formato vision-language-action, heredado de OpenVLA.
- Politica condicionada por fase: la utilidad de accion depende de la fase de la maniobra.
- Deteccion de llegada al destino mediante una cabeza dedicada con compuerta temporal (tres frames consecutivos, umbrales 0,81 para candidato y 0,93 para llegada final).
- Razonamiento multi-paso implicito en la secuencia de maniobras hasta la llegada.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling o function calling: no documentado.
- Modo de razonamiento explicito (etiquetas think), vision general, audio: no disponible.

## Casos de uso

- Investigacion en navegacion aerea: reproducir los experimentos del articulo cargando el checkpoint y la cabeza de llegada con el layout de directorios intacto, lo que permite comparar resultados con las cifras publicadas.
- Evaluacion de politicas VLA en simulacion: usar la politica como linea base para medir el efecto de la geometria de demostraciones frente a las ablaciones (Terminal-r1, sin ruta, sin sonda, SFT continuado) cuando se publiquen.
- Desarrollo de sistemas de parada autonoma: la cabeza de llegada, con su compuerta temporal de tres frames, sirve como modulo independiente para decidir cuando un agente ha alcanzado un objetivo con radio de 20 m.
- Experimentos de RL con GRPO: el checkpoint es un punto de partida afinado para estudiar funciones de utilidad condicionadas por fase en tareas de control continuo.
- Docencia y formacion: el par politica mas cabeza de llegada ilustra la separacion entre control de maniobras y deteccion de eventos en pipelines de robotica.
- Integracion en plataformas de simulacion de drones: al heredar la interfaz de OpenFly-Platform, los pesos pueden conectarse a escenarios del dataset OpenFly para pruebas de navegacion guiada por lenguaje.
- Verificacion de integridad en produccion de investigacion: el manifiesto y `SHA256SUMS` permiten validar que los bytes coinciden con los usados en los experimentos del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de la politica ocupa 27,2 GB en float32; se necesita al menos esa cantidad mas el backbone visual congelado y el tokenizador cargados desde upstream, por lo que en la practica se requieren mas de 30 GB de VRAM en precision completa.
- GPU recomendadas: A100 (40/80 GB) o H100 para el checkpoint en float32; no se documentan requisitos oficiales.
- Cabeza de llegada: 77 MB, ejecutable en cualquier GPU consumer con caracteristicas de la politica ya calculadas.
- Cabe en GPU consumer: no en precision completa; no se proporcionan pesos cuantizados ni instrucciones de conversion.
- Opciones de despliegue: el autor documenta un flujo basado en el artefacto de codigo del articulo con las variables `CHECKPOINT` y `ARRIVAL_HEAD`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| From Maneuvers to Arrival (este) | 7.000 M (politica) + 19,2 M (cabeza) | No disponible | Navegacion aerea VLA con GRPO | mixed-upstream (MIT + Llama 2) | Pesos en HF, codigo en artefacto aparte |
| IPEC-COMMUNITY/openfly-agent-7b | 7.000 M | No disponible | Navegacion aerea VLA (modelo base) | MIT | Publico en HF |
| OpenVLA (referencia upstream de arquitectura) | 7.000 M | No disponible | Manipulacion robotica VLA | No disponible en esta informacion | Publico |
| Ablaciones del articulo (Terminal-r1, sin ruta, sin sonda, SFT continuado) | 7.000 M | No disponible | Variantes de la politica | mixed-upstream | No alojadas durante la revision |

## Limitaciones y advertencias

- Es un artefacto de investigacion en revision: el articulo no esta aceptado y la citation se anadira despues del periodo de revision.
- Los pesos son solo una parte del sistema; sin el artefacto de codigo (evaluador, trayectorias y scripts de metricas) no se pueden reproducir los resultados.
- El layout de directorios debe mantenerse intacto; el evaluador lee `config.json` y `dataset_statistics.json` relativos al checkpoint.
- La compuerta temporal de la cabeza de llegada (umbrales 0,81 y 0,93, tres frames) se configura en el evaluador, no en los pesos, por lo que un uso fuera de ese evaluador requiere reimplementarla.
- Licencia mixta: hereda la Llama 2 Community License, con las restricciones de uso comercial que esta impone; el repositorio no relicencia los pesos.
- El backbone visual y el tokenizador deben obtenerse de la release upstream; no estan incluidos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Entrenado en simulacion (dataset OpenFly); no hay evidencia de transferencia a vuelo real.
- No se ofrecen pesos cuantizados ni soporte para frameworks de inferencia estandar, lo que limita el despliegue en hardware consumer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aerialuamanon/from-maneuvers-to-arrival-weights
- Modelo base: https://huggingface.co/IPEC-COMMUNITY/openfly-agent-7b
- Dataset OpenFly: https://huggingface.co/datasets/IPEC-COMMUNITY/OpenFly
- Plataforma y licencia upstream: https://github.com/SHAILAB-IPEC/OpenFly-Platform
