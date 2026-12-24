# MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi

## Resumen

`MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi` es un repositorio de Hugging Face que contiene un adaptador LoRA entrenado sobre el modelo base `ytu-ce-cosmos/turkish-gpt2`, un transformer causal tipo GPT-2 de aproximadamente 124 millones de parametros preentrenado en turco. El adaptador se desarrollo como ejemplo practico dentro del curso "Büyük Dil Modelleri (LLM) Uygulamaları Dersi" del programa İBB İSMEK, con el objetivo de demostrar el proceso de ajuste fino eficiente en parametros sobre un modelo linguistico turco.

El adaptador anade aproximadamente 1,17 millones de parametros entrenables (alrededor del 0,94 % del total del modelo base) mediante LoRA con rango 8, alpha 16 y dropout 0,05, aplicado sobre las capas `c_attn`, `c_proj` y `c_fc`. El entrenamiento se realizo durante 100 pasos en Google Colab sobre CPU, con un conjunto de datos muy reducido de pares pregunta-respuesta relacionados con el contenido del curso.

Es relevante como material didactico y como referencia minima de uso de PEFT con modelos GPT-2 en turco, pero no constituye un modelo de proposito general: el repositorio no funciona de forma autonoma y requiere cargar el modelo base por separado. El tamano del repositorio es de 0,0 GB (solo contiene los archivos del adaptador) y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 causal (transformer decoder-only) con adaptador LoRA |
| Parametros totales | Aproximadamente 124 millones (modelo base) + 1,17 millones (adaptador LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA en `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `ytu-ce-cosmos/turkish-gpt2`, un transformer causal decoder-only de arquitectura GPT-2 con aproximadamente 124 millones de parametros, preentrenado sobre texto en turco. Sobre el se aplica un adaptador LoRA mediante la libreria PEFT (version 0.22.0) con tarea `CAUSAL_LM`, rango `r=8`, `alpha=16`, dropout 0,05 y capas objetivo `c_attn`, `c_proj` y `c_fc`. Los pesos del modelo base permanecen congelados durante el ajuste.

El entrenamiento se llevo a cabo en Google Colab sobre CPU durante 100 pasos, usando un conjunto de datos pequeno de pares pregunta-respuesta sobre el contenido, la duracion y los requisitos del curso. No se documenta el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. El adaptador se almacena en la subcarpeta `turkish-gpt2_IBB_LLM_Uygulamari/` del repositorio, por lo que la carga requiere especificar el parametro `subfolder`.

## Capacidades

- Generacion de texto en turco en formato de completado, no de chat; el autor recomienda usar el formato `Soru: ... Cevap:` o `### SORGU: ... ### CEVAP:`.
- Respuesta a preguntas sobre el contenido y la logistica del curso İSMEK de aplicaciones LLM.
- Ajuste fino ligero demostrativo: sirve como ejemplo reproducible de carga y uso de un adaptador LoRA con `transformers` y `peft`.
- Generacion determinista (`do_sample=False`) o con muestreo (`temperature=0.7`, `top_p=0.9`) configurable.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; el modelo esta orientado exclusivamente al turco.
- Modo de razonamiento, vision o audio: no disponible.

## Casos de uso

- Demostracion didactica de ajuste fino con LoRA: el repositorio ilustra paso a paso la carga de un modelo base GPT-2 turco, la aplicacion de un adaptador PEFT y la generacion de texto en un cuaderno de Colab, con ejemplos de codigo listos para ejecutar.
- Formacion tecnica sobre PEFT y `transformers`: puede usarse como plantilla para que estudiantes comprendan la diferencia entre pesos base congelados y parametros entrenables (0,94 % en este caso) y las implicaciones de almacenar solo el adaptador.
- Prototipado de un asistente de preguntas frecuentes sobre un curso concreto: con un dataset pequeno de pares pregunta-respuesta se puede ajustar el adaptador para responder sobre temario, horarios y requisitos, siempre que se acepte una calidad limitada.
- Reproduccion de experimentos en entornos sin GPU: al haberse entrenado en CPU en Google Colab, sirve como referencia para validar pipelines de entrenamiento en recursos muy limitados.
- Evaluacion comparativa de estrategias de ajuste ligero: su configuracion LoRA concreta (r=8, alpha=16, dropout 0,05, capas `c_attn`, `c_proj`, `c_fc`) puede tomarse como linea base para comparar con otras configuraciones sobre el mismo modelo base.
- Base para experimentos academicos con GPT-2 turco: investigadores pueden reutilizar el adaptador como punto de partida para estudiar el efecto de pocos pasos de entrenamiento (100) sobre un modelo de 124 millones de parametros.
- Integracion en cuadernos de docencia: el codigo de carga con `subfolder="turkish-gpt2_IBB_LLM_Uygulamari"` es util para ensenar a manejar repositorios de adaptadores con estructura no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un modelo GPT-2 de 124 millones de parametros en precision fp32 se situa en torno a 0,5 GB de pesos, cantidad que puede inferirse pero no esta documentada en la informacion proporcionada.
- GPU recomendadas: no disponible; el autor entreno en CPU de Google Colab, lo que sugiere que la inferencia es viable incluso sin GPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos pocos cientos de MB de VRAM, aunque el dato no esta confirmado en la informacion disponible.
- Opciones de despliegue: `transformers` con `peft` (unica via documentada), mediante `AutoModelForCausalLM.from_pretrained` y `PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ismek_LLM_Uygulamari_Dersi (este) | 124 M base + 1,17 M LoRA | No disponible | Adaptador LoRA sobre GPT-2 turco | No disponible | Repositorio HF publico, 0 descargas |
| ytu-ce-cosmos/turkish-gpt2 | 124 M | No disponible | GPT-2 preentrenado en turco | No disponible | Repositorio HF publico |
| Otros modelos turcos de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: el repositorio solo contiene el adaptador LoRA; sin cargar `ytu-ce-cosmos/turkish-gpt2` no funciona.
- No es un asistente conversacional general; el autor lo describe explicitamente como un ejemplo de ajuste fino con LoRA.
- El conjunto de datos de entrenamiento es muy pequeno y el entrenamiento duro solo 100 pasos, por lo que la calidad de las respuestas es limitada y puede contener repeticiones y texto incoherente.
- Riesgo elevado de alucinaciones y respuestas incorrectas o inconsistentes, incluso sobre el dominio del curso.
- Restricciones de licencia para uso comercial: no disponible; el repositorio no declara licencia.
- Idiomas: solo turco; no se ha documentado capacidad multilingue.
- Longitud de contexto y limites de generacion no documentados.
- El adaptador requiere especificar `subfolder="turkish-gpt2_IBB_LLM_Uygulamari"` en `PeftModel.from_pretrained`; omitirlo produce el error `OSError: Can't find 'adapter_config.json'`.
- El tokenizer de GPT-2 no tiene `pad_token` propio; el autor recomienda asignar `eos_token` como `pad_token`.
- Sin resultados de benchmarks publicados que permitan evaluar su rendimiento frente a alternativas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/MuhammetOzturk/Ismek_LLM_Uygulamari_Dersi
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-gpt2
