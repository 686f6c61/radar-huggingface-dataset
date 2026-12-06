# faridab/abides-mm-shock-models

## Resumen

`abides-mm-shock-models` es una coleccion de prototipos de investigacion de politicas de market-making entrenadas con aprendizaje por refuerzo sobre el simulador de mercados ABIDES. El autor, `faridab`, publica tres variantes: tres politicas PPO independientes (una por agente) entrenadas con Stable-Baselines3 contra pares congelados, y dos politicas MAPPO (actor compartido con critico centralizado) que se diferencian en la funcion de recompensa, una con recompensa de equipo y otra con recompensa individual como grupo de control.

No se trata de un modelo de lenguaje ni de una red neuronal de gran tamano: el espacio de observacion es de tan solo 7 caracteristicas y el espacio de acciones es discreto con 6 opciones (retirar ambas ordenes, cotizar ambas estrechas, cotizar ambas amplias, solo bid, solo ask, mantener ordenes). El entrenamiento se realizo en CPU durante entre 128 y 200 episodios cortos, y el propio autor advierte que los agentes resultantes se comportan de forma cercana al azar.

La relevancia de este repositorio es metodologica, no practica: sirve como referencia reproducible de un pipeline de RL aplicado a simulacion de mercados y como ejemplo de publicacion de prototipos negativos. No debe emplearse para operar en mercados reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPO (Stable-Baselines3) y MAPPO (actor compartido + critico centralizado, PyTorch) |
| Parametros totales | no disponible (politicas pequenas; el autor no publica recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observacion de 7 caracteristicas por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de Stable-Baselines3 (`independent_ppo/`) y state dicts de PyTorch (`team2.pt`, `individual2.pt`) |

## Arquitectura y entrenamiento

Las politicas `independent_ppo/` son tres agentes PPO de Stable-Baselines3 entrenados de forma alterna contra pares congelados, un esquema de self-play por turnos. Las variantes MAPPO comparten un actor y emplean un critico centralizado; la diferencia entre `team2.pt` y `individual2.pt` es la senal de recompensa: beneficio de equipo frente a beneficio individual, esta ultima como grupo de control experimental.

El entorno es el simulador ABIDES, con un espacio de acciones discreto de 6 elementos y un vector de observacion de 7 caracteristicas. El entrenamiento se realizo en CPU durante 128-200 episodios cortos, un regimen muy por debajo de lo habitual en RL aplicado a mercados. El autor declara explicitamente que la evaluacion encontro comportamientos cercanos al azar. No se documentan detalles de red (capas, unidades), hiperparametros, composicion del dataset ni tecnicas de estabilizacion.

## Capacidades

- Seleccion de accion discreta entre 6 opciones de cotizacion y gestion de ordenes en el simulador ABIDES.
- Aprendizaje multiagente mediante PPO independiente con pares congelados.
- Coordinacion de equipo mediante MAPPO con critico centralizado y recompensa compartida.
- Comparacion controlada de esquemas de recompensa (equipo frente a individual).
- No soporta tool calling, function calling, agentes de razonamiento ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Reproduccion de un pipeline de RL multiagente sobre ABIDES: util como esqueleto de codigo para montar experimentos propios de market-making simulado.
- Estudio de esquemas de recompensa en entornos cooperativos: comparar `team2.pt` e `individual2.pt` permite analizar como cambia el comportamiento al pasar de recompensa de equipo a individual.
- Docencia en aprendizaje por refuerzo aplicado a finanzas: ejemplo compacto de self-play con pares congelados y de MAPPO con critico centralizado.
- Baseline negativo en publicaciones: referencia de rendimiento cercano al azar contra la que medir mejoras de nuevos agentes.
- Pruebas de infraestructura de simulacion: validar integracion de Stable-Baselines3 y PyTorch con el entorno ABIDES antes de escalar experimentos.
- Analisis de sensibilidad al numero de episodios: el regimen de 128-200 episodios permite estudiar el infraentrenamiento en RL financiero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluacion encontro a los agentes con un comportamiento cercano al azar, sin cifras concretas de rendimiento, Sharpe, PnL ni metricas de simulacion.

## Requisitos de hardware

- Inferencia en CPU: las politicas son pequenas y el entrenamiento original se hizo en CPU, por lo que la inferencia no requiere GPU.
- VRAM estimada: no disponible; presumiblemente unos pocos MB dada la ausencia de red profunda documentada.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, aunque no es necesario emplearla.
- Despliegue: carga directa con Stable-Baselines3 (`PPO.load`) para `independent_ppo/` y `torch.load` para los state dicts MAPPO.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abides-mm-shock-models | PPO / MAPPO | ABIDES | 128-200 episodios en CPU | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que no son estrategias de trading y de que no deben usarse para operar.
- El comportamiento evaluado es cercano al azar, por lo que carecen de valor predictivo o de politica util.
- Entrenamiento muy corto (128-200 episodios) en CPU, insuficiente para converger en entornos de mercado.
- Licencia no especificada: no hay garantia de uso comercial ni de redistribucion.
- Sin documentacion de arquitectura de red, hiperparametros ni semillas, lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste al simulador ABIDES concreto y a la configuracion de agentes congelados.
- No aptos para produccion, investigacion aplicada ni asesoramiento financiero.

## Enlaces

- Hugging Face: https://huggingface.co/faridab/abides-mm-shock-models
