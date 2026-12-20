# joshuaswarren/SelfForge-35B

## Resumen

SelfForge-35B es un modelo de lenguaje de pesos abiertos orientado a generacion de codigo y sistemas, desarrollado por joshuaswarren sobre el modelo base Qwen/Qwen4-35B-A3B. Su rasgo diferencial es el metodo de entrenamiento: un bucle automatizado de auto-mejora en el que el propio modelo escribe parches reales de kernels GPU y de ingenieria de sistemas, los compila y verifica sobre hardware fisico, y solo promociona nuevos pesos al repositorio principal cuando superan benchmarks de retencion sin regresiones.

La version recomendada actual es Gen-6, obtenida mediante un "soup" de pesos MoE con mezcla lineal determinista de proporcion 0,80/0,20 entre el checkpoint fusionado base y el checkpoint tras RL. Se distribuye en formato GGUF (Q4_K_M, Q8_0, IQ2_XS, IQ1_M, IQ1_S), MLX 4-bit para Apple Silicon y un adaptador LoRA F16 en GGUF, con licencia Apache 2.0 y ejecucion local via llama.cpp o MLX sin dependencia de la nube.

Su relevancia actual radica en que combina un modelo MoE de tamano medio (35B en la nomenclatura del autor) con un pipeline de evaluacion y promocion reproducible, y en que ofrece cuantizaciones de baja precision que permiten despliegue en equipos de consumo mediante offload de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixed-of-Experts), clase Qwen4MoeForConditionalGeneration |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0, Q4_K_M, IQ2_XS, IQ1_M, IQ1_S; MLX 4-bit; MLX 3-bit (repo hermano); LoRA F16 en GGUF |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (MLX y BF16), adaptador LoRA GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4 con aproximadamente 35B de parametros totales y unos 3B activos por token. Sobre esa base se aplica un proceso de auto-mejora automatizado: el modelo genera parches de codigo para kernels GPU y tareas de ingenieria de sistemas, estos se compilan y verifican en hardware real, y tanto los aciertos verificados como las trazas de fallo se incorporan a nuevos conjuntos de entrenamiento. La promocion de pesos al repositorio principal esta condicionada a superar benchmarks held-out sin regresiones.

La release Gen-6 se construye mediante un MoE soup lineal determinista con pesos 0,80/0,20 (`0.80 * merged-s0 + 0.20 * merged-s1rl`), implementado en `scripts/moe_soup_merge.py` del toolkit del autor. El autor reporta que la mezcla supera tanto al incumbente Gen-4 como al checkpoint RL sin soup, que este ultimo presenta regresiones. Los GGUF se convirtieron y cuantizaron con llama.cpp b13494, primera etiqueta que registra Qwen4MoeForConditionalGeneration en el convertidor `qwen4exp`. Se emplea tambien un adaptador LoRA F16 especializado para Apple Silicon, con 6/6 sondas de plantilla de chat frente a 0/6 del modelo base.

## Capacidades

- Generacion de texto y codigo, con enfasis declarado en codigo de sistemas y kernels GPU (CUDA).
- Razonamiento y resolucion de tareas de programacion verificables mediante compilacion y ejecucion.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en llama.cpp (CUDA, Metal, ROCm, Vulkan) y MLX, sin dependencia de la nube.
- Soporte de cuantizaciones de baja precision con offload de expertos MoE (`-ot`) para entornos con poca VRAM.
- Adaptador LoRA F16 para Apple Silicon que mejora la adherencia a la plantilla de chat.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion y revision de kernels CUDA y codigo de sistemas: el modelo esta entrenado especificamente con parches de kernels GPU compilados y verificados, por lo que es adecuado para asistir en optimizaciones de bajo nivel donde la correccion debe validarse ejecutando el codigo.
- Asistente de programacion local en estaciones de trabajo sin conexion: al ejecutarse con llama.cpp o MLX sobre GPU de consumo o Apple Silicon, permite autocompletado y refactorizacion sin enviar codigo propietario a servicios externos.
- Integracion en pipelines de CI/CD para revision automatica de parches: el modelo puede generar candidatos de parche y el pipeline de compilacion y tests actua como verificador, replicando el bucle de auto-mejora con el que fue entrenado.
- Optimizacion de rendimiento de aplicaciones: con el benchmark OptBench-v4 como referencia, el modelo esta orientado a proponer cambios que mejoren tiempos de ejecucion (el autor reporta un delta medio de speedup de +0,0031 en Gen-6).
- Despliegue en Apple Silicon: la variante MLX 4-bit (aproximadamente 31,26 GB, 7 shards safetensors, solo texto) y el adaptador LoRA F16 permiten uso en Macs de 32 GB o mas de memoria unificada.
- Entornos con VRAM limitada: las cuantizaciones IQ1_M, IQ1_S e IQ2_XS, junto con el offload de expertos de llama.cpp, permiten ejecutar el modelo en configuraciones hibridas GPU + CPU con 32-64 GB de RAM de sistema.
- Experimentacion en investigacion sobre auto-mejora: el repositorio incluye checkpoints intermedios (Gen-5, Gen-6 staging) y scripts de mezcla, utiles para reproducir el pipeline de promocion y estudiar el efecto del MoE soup frente al RL puro.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (Coding Canary-50 en modo greedy y OptBench-v4):

| Modelo | Coding Canary-50 | Regresiones vs incumbente | Mean Reward | OptBench-v4 Pass | Mean Speedup Delta |
|---|---:|---:|---:|---:|---:|
| Gen-6 merged-soup (0,80/0,20) | 47 / 50 | 0 | 0,940 | 47 / 60 | +0,0031 |
| Gen-4 incumbente (merged-s0) | 46 / 50 | baseline | 0,920 | 47 / 60 | baseline (0,8506) |
| Gen-6 RL-merged (sin soup) | 40-42 / 50 | con regresiones | 0,800-0,840 | 47 / 60 | -0,0078 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según los tamanos de fichero publicados en el repo):
  - Q4_K_M: 35,52 GB de pesos; requiere aproximadamente 36-40 GB de memoria total, o menos con offload de expertos a RAM.
  - Q8_0: 59,08 GB de pesos; requiere aproximadamente 60-64 GB de memoria total.
  - MLX 4-bit: aproximadamente 31,26 GB (7 shards safetensors).
  - Cuantizaciones IQ1/IQ2: no se indica el tamano exacto en la informacion disponible; el autor senala que siguen soportadas para configuraciones de baja VRAM.
- GPU recomendadas segun el autor: NVIDIA RTX 30/40/50 (RTX 3050 a RTX 5090), RTX PRO 6000, DGX Spark, L40S, A100, H100, H200 y B200; AMD Radeon RX 7000/9000 e Instinct; Intel Arc; Apple Silicon M1 a M6 con 32-128 GB+ de memoria unificada.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M o inferiores y, en configuraciones de 6-32 GB de VRAM, mediante offload de expertos MoE (`-ot`) combinado con 32-64 GB+ de RAM de sistema.
- Opciones de despliegue: llama.cpp (>= b13494 para los GGUF de Gen-6; CUDA, Metal, ROCm, Vulkan), MLX en Apple Silicon, `llama-cli` para pruebas de humo. El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API, aunque no se detalla en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B (Gen-6) | 35B totales / ~3B activos (MoE) | no disponible | Coding Canary-50: 47/50; OptBench-v4: 47/60 | Apache 2.0 | GGUF, MLX, LoRA en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (MoE) | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| SelfForge-35B Gen-4 (incumbente) | 35B totales / ~3B activos (MoE) | no disponible | Coding Canary-50: 46/50; OptBench-v4: 47/60 | Apache 2.0 | GGUF, MLX en el mismo repo |
| SelfForge-35B Gen-6 RL-merged (sin soup) | 35B totales / ~3B activos (MoE) | no disponible | Coding Canary-50: 40-42/50; OptBench-v4: 47/60 | Apache 2.0 | artefactos de staging |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado principalmente con codigo y datos en ingles, es previsible un sesgo hacia ese dominio y idioma.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; en tareas de codigo, la verificacion mediante compilacion y tests es recomendable antes de aceptar parches generados.
- Limitaciones de contexto o idioma: el unico idioma declarado es ingles (`en`); la longitud de contexto no esta publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B, cuya licencia no se detalla en la informacion disponible.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no deben inferirse tamanos de pesos o VRAM a partir de la etiqueta 35B.
- Los GGUF de Gen-6 requieren llama.cpp >= b13494; versiones anteriores no registran la arquitectura Qwen4MoeForConditionalGeneration en el convertidor.
- El modelo esta especializado en codigo de sistemas y kernels GPU; su rendimiento en tareas generales de lenguaje no esta documentado.
- El checkpoint RL sin soup presenta regresiones frente al incumbente (40-42/50 en Coding Canary-50), por lo que no debe desplegarse en produccion.
- La variante MLX 4-bit es solo de texto; no hay soporte multimodal documentado.

## Enlaces

- Repositorio principal: https://huggingface.co/joshuaswarren/SelfForge-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Coleccion SelfForge: https://huggingface.co/collections/joshuaswarren/selfforge-6b207335f9ec349a4bfb8a29
- Toolkit y scripts de mezcla: https://github.com/joshuaswarren/SelfForge-Toolkit
- GGUF Q4_K_M (Gen-6): https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen6-Q4_K_M.gguf
- GGUF Q8_0 (Gen-6): https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen6-Q8_0.gguf
- MLX 4-bit (Gen-6): https://huggingface.co/joshuaswarren/SelfForge-35B/tree/main/SelfForge-35B-Gen6-MLX-4bit
- LoRA F16 GGUF (Gen-6, Apple Silicon): https://huggingface.co/joshuaswarren/SelfForge-35B/resolve/main/SelfForge-35B-Gen6-F16-LoRA.gguf
- Repos hermanos: https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-3bit, https://huggingface.co/joshuaswarren/SelfForge-35B-MLX-4bit, https://huggingface.co/joshuaswarren/SelfForge-35B-Gen5, https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6, https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-GGUF, https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-MLX-4bit, https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-AppleSilicon-LoRA
