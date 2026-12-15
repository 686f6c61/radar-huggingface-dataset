# AEmotionStudio/zonos3-mini-models

## Resumen

ZONOS3-Mini es un modelo compacto de texto a voz (TTS) desarrollado por Zyphra, distribuido aqui como espejo en safetensors por AEmotionStudio para integrarlo en el descargador de la aplicacion MAESTRO. El modelo cubre 43 idiomas y ofrece clonacion de voz, diseno y control de voz, salida en streaming a 44,1 kHz y edicion de habla. La ficha describe el espejo `AEmotionStudio/zonos3-mini-models`, que reproduce fielmente los checkpoints originales de `Zyphra/ZONOS3-Mini` en un formato sin pickle.

El espejo reorganiza los checkpoints PyTorch (`.pth`/`.pt`) en carpetas descargables por partes: el modelo de lenguaje en bf16, dos decodificadores iSTFT causales (uno podado y otro completo), el codificador de hablante de 192 dimensiones, 27 voces predefinidas, el codificador del codec y un LoRA de edicion de habla junto con el alineador forzado FuseAlign. Ningun valor de tensor se modifica respecto al original: cada conversion se verifico tensor a tensor (nombre, dtype, forma y bytes) y se publica un `sha256.json` con el hash de cada fichero.

Es relevante porque ofrece una alternativa de TTS multilingue con clonacion de voz bajo licencia Apache 2.0, en un formato (safetensors) mas seguro y portable que los checkpoints pickle originales, y con una estructura modular que permite descargar solo las partes necesarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje autorregresivo con codec neuronal (encoder/decoder iSTFT causal) y codificador de hablante; incluye LoRA de edicion y alineador forzado FuseAlign |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el espejo distribuye pesos en bf16; no se mencionan variantes cuantizadas) |
| Idiomas soportados | 43: en, fr, es, de, it, pt, nl, pl, ru, sv, tr, uk, cs, da, fi, el, hu, no, ro, sk, bg, zh, ja, ko, ar, he, vi, id, th, tl, ms, ka, hi, bn, ta, te, mr, gu, kn, ml, pa, or, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layouts `flat` y `maestro-tree/1`); el modelo base upstream usa `.pth`/`.pt` |

## Arquitectura y entrenamiento

ZONOS3-Mini combina un modelo de lenguaje (`core/lm/zonos3_mini/`, en bf16) con un codec neuronal que incluye un decodificador iSTFT causal. El espejo ofrece dos variantes del decodificador: una podada (`keep2_plain`) y una completa (`full_mr`), ambas ensambladas a partir de `generator.pt` y de los checkpoints de cabeza (`step_0050000.pt`). El codificador de hablante (`ownmect_s2`) produce embeddings de 192 dimensiones, lo que habilita la clonacion y el control de voz. El codificador del codec (`codec_encoder/`) se usa para clips de referencia y edicion de habla, y su profesor semantico son las primeras 16 capas de `facebook/w2v-bert-2.0` (MIT).

Para la edicion de habla se incluye un adaptador LoRA (`edit/`) y el alineador forzado FuseAlign (`Zyphra/fusealign`). La salida es en streaming a 44,1 kHz. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. El articulo asociado es arXiv 2611.16525, referenciado en el repositorio upstream.

## Capacidades

- Sintesis de voz (text-to-speech) en 43 idiomas.
- Clonacion de voz a partir de clips de referencia mediante el codificador de hablante de 192 dimensiones.
- Diseno y control de voz (voice design y steering) con 27 voces predefinidas incluidas.
- Edicion de habla mediante LoRA y alineador forzado FuseAlign.
- Salida en streaming a 44,1 kHz.
- Codificador de codec para clips de referencia y edicion.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Audiolibros y narracion multilingue: el modelo genera voz en 43 idiomas con 27 voces predefinidas, lo que permite producir narraciones consistentes sin grabar locuciones.
- Clonacion de voz con consentimiento: a partir de un clip de referencia, el codificador de hablante de 192 dimensiones permite reproducir la voz de un hablante autorizado en nuevos textos.
- Edicion de habla en postproduccion: el LoRA de edicion y el alineador FuseAlign permiten modificar segmentos concretos de una grabacion sin regenerar todo el audio.
- Asistentes de voz en tiempo real: la salida en streaming a 44,1 kHz y el decodificador causal iSTFT facilitan la reproduccion progresiva en aplicaciones interactivas.
- Localizacion de contenido audiovisual: la cobertura de 43 idiomas permite doblar o generar pistas de voz para mercados distintos con un unico modelo.
- Integracion en aplicaciones de escritorio: el espejo en safetensors esta pensado para descargadores in-app (MAESTRO), lo que simplifica la distribucion de un TTS sin pickle en entornos de usuario final.
- Prototipado de interfaces de voz: el diseno y control de voz permiten ajustar timbre y estilo antes de fijar una voz de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El espejo remite al repositorio upstream para evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 12,9 GB y el modelo de lenguaje se distribuye en bf16, por lo que se requiere una GPU con memoria suficiente para cargar las partes que se usen.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del subconjunto de componentes cargados (por ejemplo, solo el LM y el decodificador podado frente al decodificador completo).
- Opciones de despliegue: el espejo esta preparado para el descargador de MAESTRO y para el codigo de inferencia de referencia `github.com/Zyphra/ZONOS3-Mini` (MIT); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones detalladas de modelos comparables de TTS multilingue con clonacion de voz, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el propio modelo base `Zyphra/ZONOS3-Mini` es la alternativa directa, pero en formato `.pth`/`.pt` (pickle) en lugar de safetensors.

## Limitaciones y advertencias

- El espejo no esta afiliado a Zyphra; para la model card oficial, evaluaciones, limitaciones y citacion hay que acudir al repositorio upstream.
- No se incluyen en el espejo las builds GGUF ni WebGPU, ni las imagenes de la model card.
- El codigo de carga upstream espera los ficheros pickle originales; el espejo usa layouts propios (`flat` y `maestro-tree/1`) que lee `zonos3/utils/weights.py` en la copia vendorizada de MAESTRO.
- Uso de voces clonadas: debe contarse con el consentimiento del hablante.
- Riesgo de sesgos y de alucinacion en la sintesis: no se documenta en la informacion disponible.
- Restricciones de licencia: Apache 2.0 para el modelo; el profesor semantico `facebook/w2v-bert-2.0` es MIT; el codigo de inferencia es MIT.
- No se dispone de datos sobre longitud de contexto, cuantizaciones ni requisitos de hardware, lo que limita la planificacion de despliegue en produccion.

## Enlaces

- Repositorio del espejo: https://huggingface.co/AEmotionStudio/zonos3-mini-models
- Modelo base upstream: https://huggingface.co/Zyphra/ZONOS3-Mini
- Codigo de inferencia: https://github.com/Zyphra/ZONOS3-Mini
- Alineador forzado: https://huggingface.co/Zyphra/fusealign
- Profesor semantico: https://huggingface.co/facebook/w2v-bert-2.0
- Articulo: arXiv 2611.16525 (referenciado en el repositorio upstream)
