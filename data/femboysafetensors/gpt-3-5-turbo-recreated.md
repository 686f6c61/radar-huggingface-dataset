# Femboysafetensors/gpt-3.5-turbo-recreated

## Resumen
`Femboysafetensors/gpt-3.5-turbo-recreated` es un adaptador LoRA (PEFT) para el modelo base LiquidAI/LFM3-1.7B que recrea el comportamiento conversacional de ChatGPT basado en GPT-3.5 Turbo de 2023. No es el modelo original: los conocimientos y la capacidad de razonamiento siguen siendo los de un modelo base de 1,7 B de parametros, pero se reproduce la identidad declarada ("ChatGPT, based on GPT-3.5 Turbo, created by OpenAI"), el corte de conocimiento de septiembre de 2021 y los patrones de formato caracteristicos (frase de encuadre breve, listas numeradas con entradillas en negrita, linea de cierre resumen).

El adaptador se distribuye tanto en formato PEFT safetensors como en GGUF (convertido con `convert_lora_to_gguf.py` de llama.cpp), lo que permite aplicarlo sobre el base en cuantizacion Q4_K_M con `llama-server --lora-scaled`. El proyecto es no oficial, sin afiliacion a OpenAI ni a Liquid AI, y se publica bajo la LFM Open License v1.0 asociada al modelo base.

Es relevante como ejemplo de ajuste fino ligero de bajo coste (entrenamiento en CPU con 119 dialogos escritos a mano mas mezcla filtrada de datasets publicos) para inducir una persona y un estilo muy especificos sobre un modelo pequeno, con fines de investigacion sobre comportamiento, evaluacion de estilos conversacionales y experimentos de roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre LiquidAI/LFM3-1.7B; r=16, alpha=32, targets `q_proj`, `k_proj`, `v_proj`, `o_proj`, `w1`, `w2`, `w3` |
| Parametros totales | No disponible (recuento sin verificar; no inferir tamano de pesos a partir de el). El adaptador GGUF ocupa ~54 MB y 232 tensores |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de despliegue usa `-c 4096` y el entrenamiento filtro ejemplos a ~510 tokens |
| Tipos de cuantizacion | El adaptador se aplica sobre el base cuantizado; ejemplo con `LFM3-1.7B-Q4_K_M.gguf`; no se enumeran otros tipos |
| Idiomas soportados | Portugues (pt) y ingles (en) |
| Licencia | LFM Open License v1.0 (`license: other`) |
| Formato de pesos | Safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) y GGUF (`GPT35_Turbo_LoRA.gguf`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA con rango 16 y alpha 32 aplicado a las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y a las capas MLP (`w1`, `w2`, `w3`) de LiquidAI/LFM3-1.7B. Incluye copia sin modificar de la plantilla de chat del base (`chat_template.jinja`), un `system_prompt.txt` recomendado con el marcador `{{CURRENT_DATE}}` y los scripts de generacion y entrenamiento (`make_data.py`, `make_mix.py`, `make_touchup.py`, `train_lora.py`, con rutas especificas de Windows).

Los datos constan de 119 dialogos escritos a mano (`dataset/train.jsonl`) mas 16 adicionales de retoque (135 en total) orientados a identidad, rechazos, corte de conocimiento, hechos y estilo, junto con una mezcla curada de datasets publicos de conversacion. Todo el material externo paso por un pipeline de filtrado: idioma PT/EN, presencia de respuesta del asistente, alternancia de turnos `user`/`assistant`, lista negra de palabras clave de seguridad, lista negra de prompts de roleplay/jailbreak y ventana de longitud de tokens (<= ~510 tokens incluyendo el prompt de sistema, medidos con el tokenizador y la plantilla de LFM3) para ajustar el presupuesto de entrenamiento en CPU. Los datasets externos no se redistribuyen en el repositorio.

## Capacidades
- Generacion de texto conversacional multi-turno en portugues e ingles.
- Recreacion de identidad y estilo de GPT-3.5 Turbo: se presenta como ChatGPT basado en GPT-3.5 Turbo de OpenAI, declara corte de conocimiento en septiembre de 2021 y responde con el tono habitual de ChatGPT.
- Formato caracteristico: frase de encuadre breve, listas numeradas con entradillas en negrita y linea de cierre resumen.
- Respuestas a preguntas factuales comunes dentro del corte de conocimiento; rechazo de preguntas posteriores al corte.
- Soporte de modo "thinking" del modelo base, desactivable mediante `enable_thinking=false` en la plantilla de chat o `--reasoning off`.
- Tool calling, capacidades de agente, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso
- Investigacion sobre personas y estilos conversacionales: comparar el comportamiento de un modelo de 1,7 B ajustado para imitar un asistente concreto frente al modelo base, usando las mismas preguntas y midiendo que caracteristicas del estilo se reproducen y cuales no.
- Experimentos de roleplay y simulacion de dialogos: el adaptador induce una identidad fija y respuestas estilisticamente consistentes, util para generar datos sinteticos de conversacion con un tono determinado.
- Evaluacion de robustez ante jailbreaks y solicitudes de roleplay: el pipeline de entrenamiento filtro prompts de jailbreak; puede usarse para medir si el adaptador mantiene los rechazos aprendidos en el conjunto escrito a mano.
- Despliegue local de bajo coste con llama.cpp: el adaptador GGUF de ~54 MB se aplica sobre un base Q4_K_M y se sirve con `llama-server --lora-scaled`, adecuado para pruebas en portatiles o equipos sin GPU dedicada.
- Estudio linguistico del portugues y el ingles en el dominio conversacional: con datos de entrenamiento en ambos idiomas, permite analizar la calidad de respuestas y el cambio de idioma del modelo ajustado.
- Prototipado de asistentes con corte de conocimiento declarado: util para demostraciones donde el requisito es que el asistente identifique sus propias limitaciones temporales y rechace preguntas fuera de su alcance.
- Banco de pruebas para tecnicas de refinamiento de bajo rango: al incluir scripts de construccion de datos y entrenamiento, sirve como plantilla reproducible para ajustar adaptadores sobre modelos pequenos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El adaptador GGUF ocupa ~54 MB y se anade al modelo base que se cargue en memoria; no se puede inferir el tamano de pesos del base a partir del recuento de parametros sin verificar del repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible. El ejemplo oficial desactiva el razonamiento y usa `LFM3-1.7B-Q4_K_M.gguf` con llama.cpp, lo que sugiere ejecucion viable en CPU o en equipos modestos, pero no se especifican requisitos.
- Opciones de despliegue: llama.cpp (`llama-server --lora-scaled GPT35_Turbo_LoRA.gguf:1.0`, requiere compilacion reciente por soporte de la arquitectura `lfm3`, ~b108xx), y Transformers + PEFT (`PeftModel.from_pretrained`, `torch.bfloat16`).
- En Windows, el fichero LoRA debe pasarse como ruta relativa; una ruta absoluta con letra de unidad rompe el analizador `FNAME:SCALE`.
- Debe llamarse a `/v1/chat/completions` y no a `/completion` en bruto, porque el modelo requiere la plantilla de chat.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Femboysafetensors/gpt-3.5-turbo-recreated | LiquidAI/LFM3-1.7B (LoRA r=16) | Adaptador; base de 1,7 B segun nombre del modelo | No disponible | LFM Open License v1.0 | Hugging Face, PEFT safetensors y GGUF |
| LiquidAI/LFM3-1.7B | Modelo original | 1,7 B segun nombre del modelo | No disponible | LFM Open License v1.0 | Hugging Face; version GGUF en LiquidAI/LFM3-1.7B-GGUF |
| GPT-3.5 Turbo original | Arquitectura propietaria de OpenAI | No disponible | No disponible | Comercial propietaria | API de OpenAI |
| Otros adaptadores LoRA de persona sobre modelos pequenos | Variable | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es una recreacion de comportamiento, no el modelo original: el conocimiento y el razonamiento son los de un modelo base de 1,7 B, con sus errores y lagunas.
- Riesgo de alucinacion: el modelo declara un corte de septiembre de 2021 y respondera con seguridad aunque su conocimiento sea limitado o incorrecto; reproduce tambien "deslices ocasionales" del estilo de GPT-3.5.
- La identidad declarada (ChatGPT/GPT-3.5 de OpenAI) es una imitacion no oficial; no debe presentarse en produccion como servicio real de OpenAI.
- Licencia: LFM Open License v1.0 (`license: other`) heredada del modelo base; deben revisarse sus condiciones antes de cualquier uso comercial.
- Idiomas limitados a portugues e ingles.
- El repositorio no redistribuye los datasets externos usados en el entrenamiento; solo los 135 dialogos escritos a mano.
- Las rutas de los scripts de entrenamiento son especificas de Windows y requieren adaptacion.
- Debe usarse el prompt de sistema recomendado (`system_prompt.txt` con `{{CURRENT_DATE}}` sustituido) y desactivar el modo thinking para obtener el comportamiento descrito.
- Sin resultados de benchmarks publicados que respalden el rendimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Femboysafetensors/gpt-3.5-turbo-recreated
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
