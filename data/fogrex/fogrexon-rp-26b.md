# Fogrex/fogrexon-rp-26b

## Resumen

Fogrexon-RP-26B-JA (v0.1) es un adaptador LoRA para rol conversacional en japones construido sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el autor Fogrex y se publica bajo licencia Apache-2.0, tanto el adaptador como el modelo base.

El adaptador se entrena con GRPO (Group Relative Policy Optimization) durante una epoca sobre datos de auto-juego local, con el objetivo de mejorar la calidad de las respuestas en escenarios de role-play en japones: coherencia de personaje, consistencia narrativa y gestion de conversaciones largas. Su relevancia practica radica en que permite especializar un modelo MoE grande con un coste de adaptacion muy bajo (un adaptador de 45,99 MB en PEFT y 22,99 MB en GGUF) y ejecutarlo en una GPU de consumo de 16 GB mediante cuantizacion QAT del modelo base.

El repositorio incluye, ademas del adaptador, una plantilla Jinja de chat, tres tarjetas de personaje V2 y presets para SillyTavern, lo que lo hace directamente desplegable en frontends de rol. La evaluacion publica con el protocolo MiniMax `role-play-bench` (100 turnos de auto-juego) esta marcada como en curso, por lo que todavia no hay resultados comparativos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | 26B en el modelo base; adaptador LoRA con r=16, alpha=32 sobre proyecciones q/k/v/o |
| Parametros activos | 4B (modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Modelo base: NF4 dense + INT4-g64 para MoE en entrenamiento, y QAT q4_0 en GGUF para inferencia; adaptador en PEFT y GGUF |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors) y GGUF; plantilla Jinja de chat incluida |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo de arquitectura transformer con mezcla de expertos de 26B parametros totales y 4B activos por token. La adaptacion se realiza con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion q, k, v y o, lo que mantiene el coste de almacenamiento en decenas de megabytes frente a los pesos completos del modelo base.

El entrenamiento combina datos generados por auto-juego local (tres tandas de 100 turnos, identificadas como `011..030`), 53 reescrituras mediante "Script Doctor", un modelo de recompensa local de 12B y un filtrado de preferencias en tres etapas. Sobre ese conjunto se aplica GRPO de una epoca con proporcion 50:50, 28 pasos, tasa de aprendizaje de 1,5e-5 y `kl_beta` de 0,06. El proceso se ejecuto en una RTX 5060 Ti de 16 GB con 10,30 GiB de memoria y sin usar API de pago. El repositorio incluye `training_config.yaml` y `REPRODUCE.md` para reproducir el entrenamiento.

## Capacidades

- Generacion de texto en japones orientada a role-play y conversacion multi-turno.
- Mantenimiento de personaje y consistencia narrativa en dialogos largos (el protocolo de evaluacion plantea hasta 100 turnos).
- Razonamiento conversacional y coherencia logica dentro de la ficcion, segun los ejes de evaluacion del protocolo MiniMax `role-play-bench` (Worlds, Basics, Logic, Knowledge, Stories, Diversity, Content Logic, Preferences).
- Compatibilidad con plantillas de chat Jinja y con frontends de rol como SillyTavern, con tres tarjetas de personaje V2 incluidas.
- Despliegue mediante `llama-server` con soporte de LoRA en GGUF y mediante PEFT con `transformers`.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Role-play conversacional en japones con SillyTavern: el adaptador se carga sobre el modelo base cuantizado y se combina con las tarjetas de personaje incluidas para mantener personajes coherentes en sesiones largas.
- Personajes NPC en videojuegos y simulaciones narrativas: el modelo puede generar dialogos de NPC con consistencia de mundo y memoria de contexto, aprovechando la ventana de 8.192 tokens configurada en el ejemplo de despliegue.
- Asistentes de escritura creativa en japones: generacion de dialogos y escenas con estilo consistente, usando los parametros recomendados (temp=0.7, top_p=0.95, repeat_penalty=1.15).
- Prototipado de chatbots de entretenimiento en local: el adaptador de 22,99 MB en GGUF permite iterar sobre variantes de personaje sin reentrenar el modelo base.
- Investigacion en RL para dialogo: la receta GRPO documentada y los scripts de reproduccion sirven como referencia para experimentos de ajuste por refuerzo con modelos de recompensa locales.
- Evaluacion de modelos de rol: el repositorio incluye la configuracion del protocolo MiniMax `role-play-bench` y registros internos de desarrollo, utiles para comparar variantes del adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que la evaluacion bajo el protocolo MiniMax `role-play-bench` (100 turnos de auto-juego, bloques de 20 turnos, puntuacion en 6 ejes, N=1) esta en curso tanto para el modelo base como para el adaptador, y que la tabla se completara cuando finalice.

## Requisitos de hardware

- El adaptador LoRA ocupa 45,99 MB en PEFT y 22,99 MB en GGUF; requiere cargar por separado los pesos del modelo base `google/gemma-4-26B-A4B-it`.
- El ejemplo de despliegue del autor usa una GPU con 16 GB de VRAM y el modelo base en GGUF QAT q4_0.
- El entrenamiento se realizo en una RTX 5060 Ti de 16 GB con NF4 dense + INT4-g64 para MoE, ocupando 10,30 GiB.
- Opciones de despliegue documentadas: `llama-server` con `--lora`, `--jinja`, `-ngl 99`, `-c 8192` y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`); y PEFT con `transformers` (`PeftModel.from_pretrained`).
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni resultados de benchmarks del adaptador o del modelo base.

## Limitaciones y advertencias

- Requiere descargar y cargar por separado los pesos del modelo base `google/gemma-4-26B-A4B-it`; el adaptador por si solo no es funcional.
- Especializado exclusivamente en japones y en role-play; su rendimiento fuera de ese dominio no esta documentado.
- La evaluacion publica con el protocolo MiniMax `role-play-bench` esta en curso, por lo que no hay evidencia cuantitativa publicada de mejora frente al modelo base.
- Los registros de `benchmarks/raw/dev/` son comprobaciones internas de desarrollo y no constituyen benchmarks publicos.
- Riesgo de alucinacion y sesgos no evaluados en la informacion disponible.
- Aunque la licencia declarada es Apache-2.0, conviene revisar el archivo `NOTICE` y los terminos del modelo base antes de un uso comercial.
- El repositorio tiene un tamano de 0,1 GB y 122 descargas en el momento de la consulta; el ecosistema y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Fogrex/fogrexon-rp-26b
- Release v0.1: https://fogrexon.github.io/models/releases/v0.1/
- Configuracion del modelo: https://fogrexon.github.io/models/models/fogrexon-rp-26b-ja/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
