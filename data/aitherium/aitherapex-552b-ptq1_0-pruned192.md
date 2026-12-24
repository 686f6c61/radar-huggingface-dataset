# Aitherium/AitherApex-552B-PTQ1_0-Pruned192

## Resumen

AitherApex-552B-PTQ1_0-Pruned192 es una cuantizacion de 1 bit ternaria (PTQ1_0) del modelo sparse Mixture-of-Experts DeepSeek-V4.1-Flash (552B parametros totales), desarrollada por Aitherium y publicada en formato GGUF. El modelo aplica ademas un prunado conjunto de expertos 192 de 384 por capa (criterio Frobenius G x U x D) con el objetivo de que el modelo activo quepa en una maquina unica de 128 GB de memoria unificada, como una NVIDIA DGX Spark GB10 o un Mac Studio de 128 GB.

Su rasgo distintivo es el uso de tablas Engram externas de 194,561 GiB en Q8_0 alojadas en NVMe, que se transmiten por streaming a 8,07 ms por token y se comparten entre builds. Segun la model card, el build alcanza 18,17 tok/s en un GB10 en reposo. Es relevante ahora porque demuestra una via practica para ejecutar modelos frontera de 552B en hardware de sobremesa con memoria unificada, a cambio de calidad frente a los builds sin prunado de la misma familia.

El modelo es texto unicamente, soporta ingles y chino, usa licencia propietaria orrl-1.0 y se distribuye como GGUF, con un repo de 274,6 GB. El autor lo marca como build heredado: recomienda para despliegues nuevos los flagships 1214 sin prunado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts disperso (sparse MoE), derivado de DeepSeek-V4.1-Flash; cuantizacion ternaria de 1 bit (PTQ1_0, GGUF type 150) con tablas Engram externas |
| Parametros totales | 552B (modelo base); expertos prunados 192 de 384 por capa |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternaria 1 bit, GGUF type 150); tablas Engram en Q8_0 |
| Idiomas soportados | Ingles, chino (en, zh) |
| Licencia | orrl-1.0 (license: other) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash, un transformer Mixture-of-Experts disperso de 552B parametros, y no se entrena desde cero: la model card describe una cuantizacion post-entrenamiento a 1 bit ternario con "Zero-Staging Sliding-Window 1-Bit Ternary" (PTQ1_0), almacenada en GGUF type 150 para el runtime `awzeal_deepseek_v4.cu`. El autor distingue este type 150 del usado en AitherZeal-35B (type 143) y de los sub-1-bit LB2.

Sobre esa cuantizacion se aplica un prunado conjunto de expertos con criterio G x U x D y norma de Frobenius, que conserva 192 de los 384 expertos alineados de cada capa. La otra pieza tecnica es el modulo Engram: tablas inmutables de 194,561 GiB en Q8_0 que residen en NVMe y se leen por streaming en 8,07 ms por token, compartidas con el build sin prunado AitherApex-552B-PTQ1_0-Full384. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset ni metodos de alineacion como RLHF o DPO, ya que estas etapas pertenecen al modelo base y no se detallan en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo y matematicas: no se detallan capacidades especificas ni benchmarks en la model card.
- Soporte de tool calling y function calling: no confirmado explicitamente para este modelo en la documentacion disponible (el autor recomienda su modelo AitherZeal-35B para cargas agente de uso diario).
- Vision y audio: no soportados (pipeline text-generation, sin componentes multimodales).
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidad especial: ejecucion con tablas Engram residentes en NVMe y streaming a 8,07 ms/token, que permite inferencia en un equipo unico de 128 GB de memoria unificada.

## Casos de uso

- Investigacion de cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el efecto combinado de cuantizacion ternaria PTQ1_0 y prunado 192/384 en un MoE de 552B, comparando contra los builds 1214 sin prunado del mismo autor (el autor reporta una KLD de 0,0884 en el flagship MixedV3-Hadamard como referencia de calidad).
- Evaluacion de memoria unificada de sobremesa: desplegar un modelo frontera de 552B en una DGX Spark GB10 con 128 GB a 18,17 tok/s permite medir de forma realista la viabilidad de agentes locales con un unico equipo.
- Streaming de memoria desde NVMe: el diseño Engram con lectura en 8,07 ms/token es un caso de estudio para arquitecturas donde los pesos frios o tablas de memoria se almacenan en disco y se sirven bajo demanda.
- Generacion de texto bilingue ingles-chino: traduccion, redaccion y resumen en ambos idiomas, que son los declarados.
- Banco de pruebas de runtimes GGUF: validar la implementacion de GGUF type 150 en `awzeal_deepseek_v4.cu` y comparar con las rutas estandar de llama.cpp.
- Analisis de sensibilidad al prunado: al estar disponibles el build prunado y el sin prunado (Full384) con las mismas tablas Engram compartidas, se puede medir directamente la perdida de calidad atribuible al prunado.
- Entornos sin GPU de datacenter: prototipos de razonamiento y generacion de codigo en servidores con CPU y NVMe rapido, donde el modelo activo cabe en 128 GB de RAM y las tablas se transmiten por disco.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este build. Los unicos datos cuantitativos disponibles son de ejecucion y, del flagship 1214 de la misma familia para comparacion referencial:

| Metrica | Este modelo (Pruned192) | AitherApex-552B-1214-MixedV3-Hadamard (flagship, no prunado) |
|---|---|---|
| KLD | no disponible | 0,0884 (Top-1 88,28 %) |
| Rendimiento en GB10 | 18,17 tok/s (reposo) | no disponible |
| Tiempo de lectura Engram | 8,07 ms/token (NVMe) | no disponible |
| Huella activa en GPU | 61,201 GiB | no disponible |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 61,201 GiB de memoria para el modelo activo (segun la model card) mas 194,561 GiB de tablas Engram Q8_0, que no necesitan residir en memoria y se sirven desde NVMe.
- GPU recomendadas: NVIDIA DGX Spark GB10 (memoria unificada de 128 GB) para el objetivo de diseno; Mac Studio de 128 GB; el autor indica que el flagship sin prunado de la familia requiere 1x o 2x H100 o nodos Blackwell de 192-256 GB.
- Cabe en GPU de consumo: no en GPUs estandar de 24-48 GB; si en plataformas de 128 GB de memoria unificada.
- Opciones de despliegue: runtime propio `awzeal_deepseek_v4.cu` sobre GGUF type 150; la model card no menciona soporte de vLLM, llama.cpp estandar, Ollama ni TGI.
- Latencia y throughput: 18,17 tok/s en GB10 en reposo; 8,07 ms por token de lectura de Engram desde NVMe.
- Almacenamiento: reservar al menos 274,6 GB para el repo y 194,561 GiB adicionales para las tablas Engram Q8_0 compartidas.

## Comparativa con modelos similares

| Modelo | Parametros | Prunado | Huella | KLD / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AitherApex-552B-PTQ1_0-Pruned192 (este) | 552B MoE | 192/384 expertos | 61,201 GiB + Engram NVMe | 18,17 tok/s en GB10; KLD no disponible | orrl-1.0 | Publicado en Hugging Face, build heredado |
| AitherApex-552B-1214-MixedV3-Hadamard | 552B MoE | no | no disponible | KLD 0,0884, Top-1 88,28 % | orrl-1.0 | Flagship recomendado por el autor |
| AitherApex-552B-1214-PTQ1_0-Full384 | 552B MoE | no | slab NVMe de 64 GB | 27,3-28,7 tok/s en 2x H100; 49,8 tok/s en Graviton 5 | orrl-1.0 | Flagship rapido |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B MoE | no disponible | 8,81 GiB GPU | 148-179 tok/s en RTX 5090 | no disponible | Modelo recomendado para agentes en workstation |

Las tres primeras comparten base, cuantizacion ternaria y tablas Engram; la diferencia es el prunado y el hardware objetivo. Fuera de la familia Aitherium no hay modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Build heredado: el propio autor recomienda para despliegues nuevos de 552B los flagships 1214 sin prunado; este modelo se mantiene para pruebas en cajas de 128 GB y para servir las tablas Engram compartidas.
- Prunado agresivo: se eliminan la mitad de los expertos por capa (192/384), con el impacto en calidad sin cuantificar en la model card.
- Cuantizacion ternaria de 1 bit: PTQ1_0 con sliding window sin staging; se trata de una cuantizacion post-entrenamiento extrema cuyos efectos sobre precision y alucinacion no estan medidos con benchmarks publicos.
- Runtime no estandar: requiere GGUF type 150 y `awzeal_deepseek_v4.cu`; no se declara compatibilidad con llama.cpp, vLLM u otros.
- Dependencia de NVMe: el rendimiento y la viabilidad en produccion dependen de la latencia del disco para las tablas Engram (8,07 ms/token), por lo que un NVMe lento degradara el throughput.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Licencia orrl-1.0 con parametro `license: other`: no se detallan en la informacion proporcionada las condiciones de uso comercial; es obligatorio revisar el archivo LICENSE del repo antes de produccion.
- Sin datos de sesgos, contexto maximo ni benchmarks de calidad verificables de forma independiente; el repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Pruned192
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Flagship 1214 MixedV3-Hadamard: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Flagship 1214 PTQ1_0 Full384: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Build sin prunado 1017 Full384: https://huggingface.co/Aitherium/AitherApex-552B-PTQ1_0-Full384
- Modelo recomendado para agentes: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Aither Model Forge: https://app.aitherium.com/forge/models
- Blog de Aitherium: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
- Manifiesto Omni de la familia: https://omni.a30.run/
