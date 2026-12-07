# jamespetts/yue2-1980s-italo-disco-lora

## Resumen

yue2-1980s-italo-disco-lora es un adaptador LoRA de tipo NAR (no autoregresivo) para el modelo de generacion musical YuE2, desarrollado por el usuario jamespetts. Su objetivo declarado era transferir un caracter de produccion y timbre propios del italo-disco de los anos ochenta a las generaciones de YuE2, actuando sobre la etapa NAR del pipeline (la que sintetiza el audio a partir de los tokens semanticos generados por la etapa AR). Se entreno sobre un corpus propio de 12 pistas generadas con IA, sin grabaciones de terceros.

El propio autor ha marcado el modelo como **deprecado**. Pruebas A/B controladas con semilla fija sobre siete adaptadores del mismo entrenador (ComfyUI-YuE2-Trainer) demostraron que estos adaptadores no producen ningun cambio audible de estilo ni de timbre en escalas de 1.0 a 2.0; el supuesto cambio de genero provenia de la palabra clave de genero situada al inicio del prompt de estilo, que dirige la etapa autoregresiva de YuE2. La causa es arquitectonica: la etapa AR de YuE2 fija melodia, armonia, ritmo y aproximadamente el 95% de la identidad instrumental y vocal antes de que se ejecute la etapa NAR, por lo que un LoRA solo-NAR no puede reescribir esos atributos.

El modelo sigue disponible en Hugging Face por valor historico y de procedencia, con 5638 descargas, pero no debe emplearse para transferencia de estilo. La recomendacion del autor es omitir estos pesos y describir el estilo italo-disco directamente en el prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre la etapa NAR de YuE2; rango 16, alpha 16 |
| Parametros totales | no disponible (pesos del adaptador: 101,5 MB en formato fusionado PEFT, 66,5 MB en formato motor sin fusionar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de YuE2; la etapa AR genera un flujo de 25 Hz de tokens semanticos MERT-v2 con vocabulario de 32.768 codigos) |
| Tipos de cuantizacion | no disponible (pesos en BF16 sobre la base `yue2_3b_bf16`) |
| Idiomas soportados | no disponible (la generacion musical no se describe por idioma; el corpus de entrenamiento es italo-disco con voces en ingles) |
| Licencia | CC BY-NC 4.0 (atribucion a m-a-p); solo uso no comercial |
| Formato de pesos | safetensors (dos variantes: `yue2_1980s_italo_disco_comfyui_fused.safetensors` en formato PEFT de ComfyUI-YuE2-Trainer y `yue2_1980s_italo_disco_engine_unfused.safetensors` en nomenclatura del motor audio.cpp) |

## Arquitectura y entrenamiento

YuE2 es un modelo de generacion musical con dos etapas: una etapa autoregresiva (AR) que produce una partitura ABC opcional y un flujo de 25 Hz de tokens semanticos MERT-v2 de 32.768 codigos, y una etapa no autoregresiva (NAR) que sintetiza el audio a partir de esos tokens. Este adaptador se entrena exclusivamente sobre la etapa NAR, por lo que solo puede influir en la textura y el timbre de la sintesis, nunca en notas, armonia o arreglo.

El entrenamiento se realizo con ComfyUI-YuE2-Trainer sobre un corpus de 12 pistas (59,3 minutos, 445 clips de 8 segundos) compuesto por 8 tomas vocales de Suno v5 y 4 alternativas con arreglos genuinamente distintos. Configuracion: rango 16, alpha 16, optimizador adamw_8bit, scheduler coseno, warmup de 50 pasos, 2000 pasos totales, caption_dropout de 0,1, muestreo temporal uniforme y semilla 20261101. Se ejecuto en una RTX 2080 Ti de 11 GB con PyTorch 2.14.1+cu130 en 25 minutos. La perdida descendio de aproximadamente 1,10 a 1,00 de forma estable.

El defecto clave documentado por el autor: el entrenador aplica un 100% de dropout del codec (solo caption de estilo, letras vacias y cero tokens semanticos), mientras que la inferencia de YuE2 en cualquier modo, incluido `cot=off`, alimenta el flujo completo de tokens semanticos generados por la AR a la etapa NAR. Esta discrepancia entre entrenamiento e inferencia invalida la transferencia de estilo.

## Capacidades

- No aporta capacidades generativas propias: es un adaptador que modifica (o pretendia modificar) el timbre y la produccion de la etapa NAR de YuE2.
- Segun la evaluacion del autor, no produce cambio audible de estilo ni de timbre en escalas de 1.0 a 2.0; solo un leve tinte de reverb y EQ a escala 4.0 y colapso en ruido a escala 8.0.
- No puede alterar notas, armonia, melodia ni arreglo, que quedan fijados por la etapa AR.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje.
- No tiene capacidades multilingues en el sentido textual.
- La palabra de activacion es `italodisco`, que debe colocarse al inicio del prompt de estilo, aunque su efecto proviene del condicionamiento textual de la AR y no de los pesos.
- El adaptador va acompanado de un flujo de trabajo de entrenamiento (`training-workflow.json`) para reproducir el proceso en ComfyUI.

## Casos de uso

- Documentacion y procedencia de experimentos: conservar el adaptador como referencia historica de un intento fallido de transferencia de estilo NAR en YuE2, util para quien investigue limitaciones de los adaptadores por etapa.
- Auditoria de entrenadores de LoRA: emplear el caso y el flujo de trabajo adjunto para verificar si un entrenador respeta el regimen de condicionamiento de inferencia (dropout del codec frente a flujo AR completo).
- Reproduccion de experimentos: cargar `training-workflow.json` en ComfyUI para replicar el entrenamiento (recordando eliminar la clave `_comment` antes de enviar a `/prompt`, ya que ComfyUI 0.42.0 la rechaza).
- Pruebas de conversion de formatos: usar los dos safetensors (fusionado PEFT y sin fusionar para audio.cpp) para validar conversiones byte a byte entre ecosistemas; la conversion documentada verifica 392 tensores con ida y vuelta correcta.
- Investigacion sobre condicionamiento por prompt: estudiar como la palabra de genero al inicio del prompt dirige la etapa AR de YuE2, lo que explica los falsos positivos de transferencia de estilo.
- Base para futuros adaptadores AR o AR+NAR: partir de este corpus y configuracion para entrenar un LoRA que actue sobre la etapa correcta y logre transferencia de estilo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta evaluaciones cualitativas A/B con semilla fija sobre siete adaptadores del mismo entrenador, incluyendo una prueba 2x2 (palabra de activacion off/on por pesos LoRA off/on) sobre el adaptador Eurodisco entrenado de forma identica y controles nativos sin cuantizar en BF16 de ComfyUI. El resultado fue ausencia de cambio audible de estilo o timbre en escalas 1.0 a 2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base YuE2 (`yue2_3b_bf16`); el adaptador anade 66,5 a 101,5 MB de pesos, despreciable frente al modelo base.
- GPU recomendadas: el entrenamiento se realizo en una RTX 2080 Ti de 11 GB; para inferencia de YuE2 en BF16 se requiere una GPU con VRAM suficiente para un modelo de 3B de parametros mas el pipeline de audio (no se especifica cifra exacta en la informacion disponible).
- Cabe en GPU de consumo: si, segun la evidencia del entrenamiento en RTX 2080 Ti de 11 GB.
- Opciones de despliegue: ComfyUI con ComfyUI-YuE2-Trainer (formato PEFT fusionado) y motor audio.cpp (formato sin fusionar con nomenclatura `layers.N.nar_*`, lora_A/lora_B).
- Latencia y throughput: no disponibles; el entrenamiento completo requirio 25 minutos en la RTX 2080 Ti.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yue2-1980s-italo-disco-lora | LoRA NAR sobre YuE2 | adaptador de 66,5-101,5 MB | no disponible | sin cambio audible (deprecado) | CC BY-NC 4.0 | Hugging Face |
| yue2-1980s-eurodisco-lora (jamespetts) | LoRA NAR sobre YuE2 | no disponible | no disponible | mismo defecto, sin cambio audible | no disponible | Hugging Face |
| YuE2 (`Comfy-Org/YuE2`) | Modelo base de generacion musical AR+NAR | 3B (BF16) | no disponible | genera audio musical completo | no disponible | Hugging Face / ComfyUI |

## Limitaciones y advertencias

- Modelo deprecado: el autor indica explicitamente que no debe usarse para transferencia de estilo.
- Limitacion arquitectonica: un LoRA solo-NAR no puede reescribir los atributos fijados por la etapa AR (melodia, armonia, ritmo, arreglo y aproximadamente el 95% de la identidad instrumental y vocal).
- Discrepancia entrenamiento-inferencia: el entrenador aplica 100% de dropout del codec, mientras que la inferencia siempre alimenta el flujo AR completo; las afirmaciones del README del entrenador sobre aprendizaje de estilo, instrumentacion y timbre vocal son falsas segun el autor.
- Confusor en la evaluacion original: se introdujo la palabra de genero `italodisco` junto con el adaptador sin control con semilla fija y LoRA desactivado, lo que atribuyo erroneamente el cambio al adaptador.
- El corpus es un "sabor de la casa" con mezcla orientada a graves y agudos suaves, no el balance canonico de 1983; la correccion medida requiere un shelf de -3,5 dB por debajo de 250 Hz mas un realce de presencia.
- Los recursos armonicos del corpus (bucles modales de verso, uso de armonica menor con V dominante, afilado v→V) no estan en el adaptador; pertenecen a la capa de composicion y llegan por el prompt de estilo o un adaptador AR.
- Licencia CC BY-NC 4.0: prohibido el uso comercial de los pesos; requiere atribucion a m-a-p.
- Riesgo de alucinacion no aplica en el sentido textual, pero si existe riesgo de atribuir efectos inexistentes a los pesos.
- Los datos de idiomas y cuantizacion no estan disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/jamespetts/yue2-1980s-italo-disco-lora
- Modelo base: https://huggingface.co/Comfy-Org/YuE2
- Adaptador hermano (Eurodisco NAR LoRA): https://huggingface.co/jamespetts/yue2-1980s-eurodisco-lora
- Entrenador ComfyUI-YuE2-Trainer: https://github.com/Starnodes2024/ComfyUI-YuE2-Trainer
- Paper de referencia (arXiv:2503.08638): https://arxiv.org/abs/2503.08638
