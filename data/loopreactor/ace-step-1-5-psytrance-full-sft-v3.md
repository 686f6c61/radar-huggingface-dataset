# loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3

## Resumen

ACE-Step-1.5-Psytrance-Full-SFT-v3 es un fine-tune completo del DiT base de ACE-Step 1.5 (2B parametros) especializado en la generacion de psytrance full-on y progressive. Lo publica el usuario loopreactor sobre el modelo base ACE-Step/acestep-v15-base, desarrollado por ACE Studio y StepFun, y sustituye por completo los pesos del DiT (1.575B parametros entrenables) en lugar de anadir un adaptador LoRA.

El modelo resuelve un problema muy concreto: generar pistas completas de psytrance de 180 segundos con estructura intro-to-outro, linea de bajo offbeat rodante, leads acido y arpegios hipnoticos, sin estructura pop ni voces. Es relevante para productores y disenadores de audio que necesitan bocetos instrumentales rapidos y controlables mediante prompts de texto y etiquetas de seccion.

El pipeline es text-to-audio, la licencia es MIT (heredada del modelo base) y el repositorio ocupa 4.9 GB, correspondientes al checkpoint safetensors de 4.79 GB / 4.46 GiB. No se han publicado datos de idiomas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de ACE-Step 1.5, fine-tune completo del decoder |
| Parametros totales | 2B (DiT base); 1.575B parametros entrenables en el fine-tune |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de audio de 180 s) |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (`ACE-Step-1.5_Psytrance_Full-SFT_v3.safetensors`, 4.79 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del DiT de ACE-Step 1.5 Base (2B parametros), que reemplaza los pesos del DiT original. El VAE y el text encoder se mantienen sin cambios respecto al modelo base. No es un LoRA ni un adaptador: el archivo safetensors contiene los pesos completos del DiT y debe colocarse directamente en la carpeta del checkpoint como `model.safetensors`, sin subcarpeta `transformer/`.

El entrenamiento uso 900 ventanas de 180 segundos extraidas de 234 pistas (541 full-on/progressive y 359 dark), con etiquetas de seccion. El split fue de 851 ventanas de entrenamiento y 49 de validacion, sin pistas compartidas entre ambos conjuntos. Se ejecutaron 15 epochs y 3,180 pasos con learning rate de 1e-5 a 1e-6 (cosine), precision bf16, durante 4.5 horas en una RTX 3090. La perdida de validacion bajo de 0.8395 en la epoch 1 a 0.8282 en la epoch 15 (mejor resultado en la ultima epoch, sin sobreajuste). Aproximadamente el 70% de la mejora de validacion se alcanzo en la epoch 4.

Un hallazgo tecnico destacable: el fine-tune nunca vio codigos de audio del LM de 5Hz durante el entrenamiento, por lo que esos codigos quedan fuera de distribucion. La recomendacion del autor es desactivar el LM (`use_lm=False`), ya que con el activado la generacion es unas 4.5 veces mas lenta (106 s frente a 24 s por pista) y termina antes (167-176 s en lugar de 175-180 s) sin ganancia consistente en estructura.

## Capacidades

- Generacion de audio musical text-to-audio a partir de prompts de texto y etiquetas de estructura.
- Especializacion en psytrance full-on y progressive: bajo offbeat rodante, leads acido, arpegios hipnoticos y percusion nitida.
- Generacion de pistas completas de 180 segundos con arreglo intro-to-outro mediante etiquetas de seccion (`[Intro]`, `[Build-up]`, `[Drop]`, `[Breakdown]`, `[Outro]`).
- Control de BPM (rango recomendado 138-150) y tonalidad (menor, con F# minor como valor verificado).
- Generacion instrumental sin voces ni estructura pop.
- Reproducibilidad mediante seeds (seeds recomendadas: 1003, 1002, 1008, 1007, 1012, 123).
- Ajuste de CFG, steps, shift y ADG para controlar el muestreo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto.

## Casos de uso

- Produccion de bocetos de psytrance: generar pistas instrumentales completas de 180 s con estructura definida por etiquetas, utiles como base para edicion posterior en un DAW.
- Generacion de loops y secciones para DJ sets: producir drops y breakdowns controlados por etiquetas de seccion y BPM para integrarlos en mezclas.
- Prototipado rapido de ideas musicales: evaluar variaciones de estilo (full-on frente a progressive) cambiando solo el prompt y la tonalidad, con 24 s de generacion por pista en una RTX 3090.
- Creacion de bandas sonoras para videojuegos o contenido audiovisual: pistas instrumentales sin voces ni estructura pop, adecuadas como musica de fondo de accion o ambientacion electronica.
- Investigacion sobre fine-tuning de modelos de difusion de audio: el modelo documenta un proceso completo de full-SFT sobre un DiT de 2B con curvas de perdida, split y configuracion reproducibles.
- Generacion de datasets sinteticos de psytrance: producir pistas etiquetadas por seccion y BPM para entrenar clasificadores o modelos de analisis musical.
- Demostraciones y evaluacion de calidad de audio: los demos incluidos estan normalizados a -14 LUFS con limitacion ligera, lo que facilita comparaciones objetivas de sonoridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son de entrenamiento e inferencia: perdida de validacion de 0.8282 en la epoch 15, 24 s por pista de 3 minutos en una RTX 3090 y pico de VRAM de aproximadamente 7.6 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: pico de ~7.6 GB segun el autor, con los ajustes verificados (30 steps, CFG 4.0, shift 3.0, ADG activado, LM desactivado, 180 s).
- GPU recomendadas: RTX 3090 (referencia del autor, 24 s por pista de 3 minutos); GPUs con al menos 8 GB de VRAM deberian ser suficientes dado el pico medido.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: el repositorio oficial ACE-Step 1.5 mediante `uv run acestep --config_path acestep-v15-psy-v3 --init_service true --init_llm false`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de audio).
- Latencia y throughput estimados: ~24 s por pista de 180 s en RTX 3090 con LM desactivado; ~106 s por pista con el LM de 5Hz activado.
- Requiere copiar la carpeta `checkpoints/acestep-v15-base/` a `checkpoints/acestep-v15-psy-v3/` y sustituir `model.safetensors` por el checkpoint descargado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step-1.5-Psytrance-Full-SFT-v3 | 2B (DiT) | 180 s | Psytrance full-on / progressive | MIT | Hugging Face, Civitai |
| ACE-Step/acestep-v15-base | 2B (DiT) | no disponible | Generacion musical general | MIT | Hugging Face |
| acestep-5Hz-lm-4B | 4B | no disponible | LM de 5Hz para ACE-Step 1.5 | no disponible | Hugging Face |

El modelo base `acestep-v15-base` es la referencia directa: misma arquitectura y licencia, pero sin especializacion en psytrance. El LM de 5Hz es un componente opcional del ecosistema ACE-Step 1.5 que el autor recomienda desactivar con este fine-tune por su lentitud y su tendencia a terminar las pistas antes de tiempo. No se dispone de datos de benchmarks comparativos entre estos modelos.

## Limitaciones y advertencias

- El LM de 5Hz activado provoca finalizacion temprana: las pistas se desvanecen desde ~160 s y terminan en 167-176 s. Workaround sugerido: renderizar 195 s y recortar.
- Mas pasos o CFG no mejora el resultado: 50-64 steps o CFG 8.5 no aportaron beneficio frente a 30 steps y CFG 4.0. Mantener CFG en 5.0 o inferior.
- No usar un cargador de LoRA: es un reemplazo completo del DiT, no un adaptador.
- Mantener las etiquetas de seccion y la duracion de 180 s: clips cortos con `[Instrumental]` suenan apagados.
- El fine-tune nunca vio codigos de audio del LM durante el entrenamiento, por lo que esos codigos estan fuera de distribucion.
- Especializacion estrecha: el modelo esta entrenado para psytrance full-on y progressive; no se ha evaluado su comportamiento en otros generos.
- Dataset pequeno (234 pistas, 900 ventanas), lo que puede limitar la diversidad estilistica y aumentar el riesgo de sobreajuste a las caracteristicas de las pistas de entrenamiento, aunque la curva de validacion no muestra sobreajuste.
- No hay datos publicados sobre sesgos, idiomas ni evaluaciones subjetivas formales.
- La licencia MIT permite uso comercial, pero se hereda del modelo base ACE-Step 1.5; conviene revisar las condiciones del proyecto original.

## Enlaces

- Hugging Face: https://huggingface.co/loopreactor/ACE-Step-1.5-Psytrance-Full-SFT-v3
- Modelo base: https://huggingface.co/ACE-Step/acestep-v15-base
- Repositorio oficial ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
- Civitai (autor boulderdash666): https://civitai.com/user/boulderdash666
