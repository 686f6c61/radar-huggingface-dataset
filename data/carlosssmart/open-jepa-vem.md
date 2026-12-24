# Carlosssmart/Open-JEPA-VEM

## Resumen

Open-JEPA-VEM (SG-VEM on LIBERO-10) es un conjunto de checkpoints de investigacion publicados por el usuario Carlosssmart para manipulacion robotica simulada en el benchmark LIBERO-10. El modelo se encuadra en la familia de world models basados en Joint Embedding Predictive Architecture (JEPA) combinados con un mecanismo de escritura selectiva en memoria ("SG-VEM", gated memory writes) y una pasarela de prediccion latente.

El paquete no son pesos estandar de `transformers`: se distribuyen como diccionarios de entrenamiento de PyTorch (repo de 0,3 GB) que requieren la arquitectura y el preprocesado del paquete Python `Open-JEPA-VEM`, con un script de descarga que verifica checksums. Su relevancia actual radica en que evalua inferencia con memoria gatada, filtrado de escrituras y puenteo predictivo bajo condiciones de degradacion (blackout de camara de 20 ticks, deslizamiento/reseteo de objetos en el tick 80), reportando mejoras cuantitativas sobre baselines markovianos.

El estudio es de semilla unica (3072) y los datos de arquitectura, licencia o idiomas no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World model basado en Open-JEPA con memoria gatada SG-VEM (detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card (el proyecto afirma licencia MIT sobre el codigo; pesos sin licencia explicita) |
| Formato de pesos | Diccionarios de entrenamiento PyTorch (`.pt`, p. ej. `sg_vem_hybrid.pt`), no compatibles con `AutoModel` |

## Arquitectura y entrenamiento

El checkpoint evaluado (`sg_vem_hybrid.pt`) corresponde a un world model que combina representaciones latentes de estilo Open-JEPA con una memoria de escritura gatada (SG-VEM). Sobre esos mismos pesos se aplican intervenciones opcionales de inferencia: filtrado de escrituras en memoria (write filter), puenteo predictivo JEPA durante el blackout de camara y reseteo de buffer ante eventos de deslizamiento.

No se dispone del numero de tokens o trayectorias de entrenamiento, composicion del dataset (mas alla del entorno LIBERO-10) ni si se empleo RLHF/DPO, dado que no es un modelo de lenguaje. La evaluacion se realizo sobre 100 episodios retenidos por condicion: 50 inicios de desarrollo (40-44) y 50 inicios ciegos estrictamente retenidos (45-49), con semilla unica 3072.

## Capacidades

- Control de manipulacion robotica simulada en el benchmark LIBERO-10.
- World modeling latente tipo JEPA para predecir transiciones de estado.
- Memoria con escritura selectiva (SG-VEM) y filtrado opcional de escrituras.
- Tolerancia a degradacion sensorial: blackout de camara de 20 ticks mediante puenteo predictivo.
- Recuperacion ante perturbaciones de objeto (deslizamiento/reseteo en el tick 80) con reseteo de buffer.
- Soporte de inferencia estandar, ungated prefix, Markov y local, evaluables con los mismos pesos.
- Capacidades multimodales (texto, audio, tool calling, agentes) no disponibles: es un modelo de robotica.

## Casos de uso

- Planificacion de manipulacion en simulacion LIBERO-10: ejecutar los checkpoints con el paquete `Open-JEPA-VEM` para reproducir las tasas de exito reportadas (38-40 % limpio).
- Investigacion en world models latentes: comparar SG-VEM frente a baselines markovianos (36 %) y local (34 %) en el mismo entorno.
- Estudio de robustez bajo perdida sensorial: simular blackout de camara de 20 ticks y medir la ganancia del puenteo JEPA (+8 pp replicados en ambos splits).
- Analisis de memoria selectiva: activar filtrado de escrituras y evaluar su efecto en condiciones limpias (40 %) y degradadas.
- Recuperacion de errores: probar reseteo de buffer ante deslizamiento/reseteo de objeto para estudiar politicas de recuperacion.
- Reproducibilidad cientifica: usar el script `download_weights.py` con verificacion de checksums para replicar experimentos en pipelines de investigacion.

## Benchmarks y rendimiento

Evaluacion en LIBERO-10 (100 episodios retenidos por condicion; 50 dev 40-44 + 50 ciegos 45-49):

| Condicion | Modelo / intervencion | Global | Dev | Blind |
|---|---|---|---|---|
| Limpio | Markov | 36 % | 38 % | 34 % |
| Limpio | Local | 34 % | 32 % | 36 % |
| Limpio | Ungated Prefix | 32 % | 34 % | 30 % |
| Limpio | SG-VEM uniform | 38 % | 32 % | 44 % |
| Limpio | SG-VEM + write filter | 40 % | 40 % | 40 % |
| Blackout camara (20 ticks) | Markov | 25 % | 28 % | 22 % |
| Blackout camara (20 ticks) | SG-VEM uniform | 31 % | 30 % | 32 % |
| Blackout camara (20 ticks) | SG-VEM + JEPA prediction bridge | 39 % | 38 % | 40 % |
| Object slip / reset (tick 80) | Markov | 9 % | 12 % | 6 % |
| Object slip / reset (tick 80) | SG-VEM uniform | 8 % | 6 % | 10 % |
| Object slip / reset (tick 80) | SG-VEM + buffer reset | 9 % | 6 % | 12 % |

## Requisitos de hardware

- VRAM estimada: no disponible (repo de 0,3 GB; los pesos concretos no se detallan).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente via el paquete Python `Open-JEPA-VEM` y su script de descarga; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento mostrado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Open-JEPA-VEM (SG-VEM) | World model JEPA con memoria gatada | no disponible | 38-40 % limpio; 39 % blackout | No disponible para pesos (MIT en codigo) | HF + GitHub |
| Baseline Markov (mismos pesos) | Politica markoviana | no disponible | 36 % limpio; 25 % blackout | No disponible | Misma evaluacion |
| Baseline Local (mismos pesos) | Politica local | no disponible | 34 % limpio | No disponible | Misma evaluacion |
| Ungated Prefix (mismos pesos) | Politica con prefijo sin gate | no disponible | 32 % limpio | No disponible | Misma evaluacion |

No se han identificado modelos externos equivalentes en la informacion disponible.

## Limitaciones y advertencias

- Estudio de semilla unica (3072): no hay intervalos de confianza multi-semilla ni validacion en mundo real.
- Tasas de exito modestas: 38-40 % en limpio y 8-9 % ante deslizamiento/reseteo de objeto.
- No son pesos `AutoModel`: requieren arquitectura y preprocesado especificos; su uso incorrecto produce resultados invalidos.
- Licencia de los pesos no explicita; la model card indica que el MIT cubre el codigo y advierte de revisar terminos de datasets y modelos externos.
- Riesgo de sobreajuste al benchmark LIBERO-10; generalizacion a otros entornos no evaluada.
- Datos de sesgos, alucinacion o cobertura idiomatica no aplicables/no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Carlosssmart/Open-JEPA-VEM
- Repositorio GitHub: https://github.com/ada-jh4026/Open-JEPA-VEM
- Documento de experimentos y limitaciones: https://github.com/ada-jh4026/Open-JEPA-VEM/blob/main/EXPERIMENTS.md
- Script de descarga: `python scripts/download_weights.py --repo-id Carlosssmart/Open-JEPA-VEM`
