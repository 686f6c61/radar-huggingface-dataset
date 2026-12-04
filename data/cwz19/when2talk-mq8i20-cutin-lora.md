# cwz19/when2talk-mq8i20-cutin-lora

## Resumen

when2talk-mq8i20-cutin-lora es un adaptador LoRA de tipo "timing head" entrenado sobre el modelo base Qwen/Qwen3-8B. Lo desarrolla el usuario cwz19 en el marco del proyecto when2talk, cuyo objetivo es resolver el problema de la toma de turno (turn-taking) en conversaciones multiagente: en una reunion con multiples agentes conversacionales, cada participante debe decidir en cada pausa o silencio si le corresponde empezar a hablar o esperar. El adaptador no genera el contenido del habla, sino unicamente la decision binaria de intervenir.

El modelo produce un unico token de decision: `A` significa empezar a hablar y `B` significa esperar. La probabilidad de inicio se calcula como `sigmoid(logit(A) - logit(B) + offset)`, y las palabras concretas las genera el modelo base congelado. Esta variante concreta, identificada como `mq8i20`, corresponde a una ronda de entrenamiento DAgger con 20 agentes que incorpora etiquetas de interrupcion a mitad de discurso (mid-speech cut-in), pensada para baselines de escucha con interrupcion aprendida.

Es relevante porque aborda un subproblema poco cubierto en la literatura de agentes conversacionales: la coordinacion temporal entre multiples modelos en una misma conversacion. Se distribuye como adaptador PEFT de pequeno tamano (0,2 GB) bajo licencia Apache 2.0, lo que facilita su reutilizacion sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder Qwen3-8B; cabeza de timing con salida de un token (`A`/`B`) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3-8B tiene aproximadamente 8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las proyecciones de atencion y MLP del modelo base Qwen/Qwen3-8B. La cabeza de decision reutiliza la salida del modelo para comparar los logits de los tokens `A` y `B`, de modo que la probabilidad de inicio de turno es `sigmoid(logit(A) - logit(B) + offset)`. El modelo base permanece congelado y solo se entrena el adaptador.

El entrenamiento se realizo mediante DAgger (Dataset Aggregation) en una configuracion de 20 agentes, incorporando etiquetas de interrupcion a mitad de discurso. La variante `mq8i20` esta disenada especificamente para decisiones mid-speech y, segun el autor, sus decisiones en pausas tienden a sobre-intervenir (over-talk), por lo que debe usarse solo para el caso de interrupcion durante el habla. El despliegue recomendado es con `w2t/disc.py --pi0 <adaptador> --shift -4.5`, o con `--shift_json {"mid": -4.5}` para el modo mid-speech.

## Capacidades

- Decision de toma de turno: clasifica en cada pausa o silencio si el agente debe hablar (`A`) o esperar (`B`).
- Deteccion de interrupcion a mitad de discurso (mid-speech cut-in), objetivo principal de esta variante.
- Integracion en sistemas multiagente de reunion con hasta 20 agentes participantes.
- Calculo de probabilidad de inicio calibrable mediante offset sobre la diferencia de logits.
- No genera contenido linguistico: el texto lo produce el modelo base congelado.
- Soporte multilingue: no disponible (depende del modelo base, no documentado en el adaptador).

## Casos de uso

- Coordinacion de agentes en reuniones simuladas: el adaptador decide en cada pausa que agente interviene, evitando solapamientos en conversaciones con hasta 20 participantes.
- Sistemas de escucha activa con interrupcion: permite que un agente interrumpa a mitad de discurso de otro cuando detecta un momento adecuado, usando las etiquetas mid-speech para las que fue entrenado.
- Baselines de investigacion en turn-taking: sirve como referencia (`pimi`, `pimx`, `rrhl`) para comparar estrategias de interrupcion aprendida en el proyecto when2talk.
- Evaluacion de politicas de dialogo multiagente: al ser un adaptador ligero, permite iterar rapidamente sobre la politica de turnos sin reentrenar el modelo base.
- Moderacion de debates automatizados: el offset calibrable permite ajustar la agresividad de intervencion segun el escenario (por ejemplo, reducir interrupciones en contextos formales).
- Experimentos de investigacion sobre DAgger aplicado a coordinacion temporal: la variante documenta una ronda concreta de agregacion de datos que puede reproducirse o extenderse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB; requiere cargar ademas el modelo base Qwen3-8B completo para inferencia.
- VRAM estimada: aproximadamente 16 GB en FP16 para el modelo base, mas el adaptador; menor con cuantizacion del base (no documentada para este adaptador).
- GPU recomendadas: A100, H100 o RTX 4090 para FP16; GPUs consumer de 16-24 GB pueden alojar el base cuantizado.
- Cabe en GPU consumer (RTX 4090, RTX 3090) si se cuantiza el modelo base; el adaptador en si es minimo.
- Despliegue: mediante el script `w2t/disc.py` del repositorio when2talk con el flag `--pi0`; compatible con el ecosistema PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| when2talk-mq8i20-cutin-lora | LoRA r16 sobre Qwen3-8B | no disponible | Turn-taking multiagente | apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | ~8B | no disponible | Generacion de texto general | no disponible en esta ficha | Hugging Face |
| Otros adaptadores when2talk (`pimi`, `pimx`, `rrhl`) | LoRA sobre Qwen3-8B | no disponible | Turn-taking | no disponible | Repositorio del proyecto |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sus decisiones en pausas sobre-intervienen (over-talk); el autor recomienda usarlo solo para decisiones mid-speech.
- No genera texto: depende completamente del modelo base Qwen3-8B congelado.
- Entrenado en una configuracion concreta de 20 agentes; el comportamiento fuera de ese regimen no esta documentado.
- Requiere un offset de calibracion especifico (`--shift -4.5`) para funcionar segun lo previsto.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base y no esta validado.
- Riesgo de alucinacion en la decision de turno no cuantificado; sin benchmarks publicados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben verificarse por separado.
- Proyecto con muy poca traccion (23 descargas, 0 likes) y sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/cwz19/when2talk-mq8i20-cutin-lora
- Repositorio del proyecto: https://github.com/WentseChen/when2talk
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
