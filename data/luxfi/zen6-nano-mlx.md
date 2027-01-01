# luxfi/zen6-nano-mlx

## Resumen

Zen 6 Nano 0.8B — MLX 8-bit es una distribucion derivada del checkpoint canonico `zenlm/zen6-nano-mlx`, publicada por `luxfi` como edicion "Lux Network" para nodos L0/L1 de Lux Network, atestacion post-cuantica e inferencia verificable on-chain. El modelo original lo desarrolla Hanzo AI, Inc. (San Francisco) junto a Zoo Labs Foundation, una organizacion 501(c)(3), y forma parte de la familia Zen 6.

Se trata de un modelo multimodal denso de 0,8B de parametros, orientado a inferencia local en dispositivos ("on-device") y a entornos edge. La variante aqui descrita esta cuantizada a 8 bits en formato Apple MLX con `group_size=64`, ocupando 1,28 GB en un unico fichero `.safetensors`. Su relevancia radica en combinar un tamano muy reducido, una ventana de contexto declarada de hasta 262.144 tokens y una licencia Apache 2.0 permisiva, lo que facilita su despliegue en portatiles Apple Silicon y en nodos sometidos a verificacion criptografica.

La ficha se basa en la model card y en los metadatos de Hugging Face disponibles; el recuento de parametros no esta verificado por la plataforma y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 0.8B: transformer denso multimodal con Hybrid Gated DeltaNet (texto y vision) |
| Parametros totales | 0,8B (recuento no verificado en el hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Capas / tamano oculto | 24 capas / 1.024 |
| Tipos de cuantizacion | MLX affine 8-bit (`group_size=64`) |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 fichero, 1,28 GB) |
| Tamano del repositorio | 1,3 GB |
| Modelo base | `zenlm/zen6-nano-mlx` (relacion: finetune) |
| Libreria | mlx |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo híbrido que incorpora Gated DeltaNet, combinando capas de atencion con mecanismos de estado lineal para reducir el coste de computo con contextos muy largos. Conta con 24 capas y un tamano oculto de 1.024, y es multimodal en texto y vision. La variante publicada por `luxfi` se obtiene cuantizando el checkpoint y original de 16-bit BF16 del modelo base `zenlm/zen6-nano-mlx` a MLX 8-bit con `group_size=64`, lo que reduce el peso a 1,28 GB.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras etapas de post-entrenamiento. Tampoco se han detallado innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido. La model card tampoco aclara si el checkpoint base sobre el que se hace el finetune coincide con el checkpoint BF16 citado.

## Capacidades

- Generacion de texto conversacional con un tamano de 24 capas y 1.024 de dimension oculta.
- Arquitectura declarada como multimodal, con soporte de texto y vision; no se detalla la resolucion de imagen ni el modulo visual.
- Ventana de contexto declarada de hasta 262.144 tokens, gracias al componente Hybrid Gated DeltaNet.
- Capacidades multilingues declaradas para ingles y chino.
- Diseno "edge" para ejecucion local en Apple Silicon mediante MLX.
- Atestacion post-cuantica y trazabilidad on-chain previstas para la edicion Lux Network.
- Soporte de tool calling, function calling y uso en agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en portatiles Mac: con 1,28 GB en MLX y 8 bits, el modelo cabe holgadamente en la memoria unificada de un MacBook con Apple Silicon y se ejecuta con `mlx-lm` o `hanzo-engine`, sin depender de la nube.
- Asistentes de escritorio con contexto largo: la ventana declarada de hasta 262.144 tokens permite mantener documentos extensos en contexto para resumenes, busqueda semantica o analisis local.
- Nodos Lux Network L0/L1: la edicion esta pensada para nodos que requieren atestacion post-cuantica y verificacion de inferencia en cadena, con un footprint de 1,28 GB compatible con hardware modesto.
- Clasificacion y extraccion de informacion multilingue en ingles y chino: modelos de 0,8B son adecuados para tareas de etiquetado, moderacion o extraccion de entidades en pipelines de alto volumen, donde el coste por token importa mas que la calidad conversacional.
- Prototipado rapido de aplicaciones conversacionales: al ser Apache 2.0 y ejecutarse en local, sirve para evaluar flujos conversacionales antes de escalar a modelos mayores.
- Procesamiento de documentos largos: combinando contexto de hasta 262.144 tokens y cuantizacion 8-bit, permite resumir contratos, actas o informes sin segmentacion previa, siempre que la calidad se valide en pruebas propias.
- Inferencia privada en edge: escenarios con datos sensibles que no pueden salir del dispositivo, aprovechando que el modelo ocupa poco mas de un gigabyte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: 1,28 GB en MLX 8-bit (un unico `.safetensors` de 1,28 GB; repo de 1,3 GB).
- GPU recomendadas: Apple Silicon (series M) para MLX; no se indican requisitos de GPU NVIDIA en la informacion disponible.
- Compatibilidad con GPU de consumo: si, cabe en memoria unificada de equipos con Apple Silicon (M1 o superiores), siempre que el runtime MLX este disponible.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `hanzo-engine serve --model luxfi/zen6-nano-mlx`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se citan como compatibles.
- Latencia y throughput: no disponible.
- Verificacion de integridad: descarga con `hf download` y comprobacion con `SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| luxfi/zen6-nano-mlx | 0,8B (no verificado) | 262.144 tokens declarados | Apache 2.0 | MLX 8-bit safetensors | Finetune de `zenlm/zen6-nano-mlx`, con atestacion post-cuantica para Lux Network |
| zenlm/zen6-nano-mlx | 0,8B (no verificado) | 262.144 tokens declarados | Apache 2.0 | MLX safetensors | Checkpoint canonico del que deriva la edicion Lux |
| Alternativas de ~0,5-1B en MLX | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas concretas en la informacion proporcionada |

No se han encontrado en la informacion proporcionada otros modelos comparables con datos de contexto y licencia verificables; la comparativa se limita al par canonico y Lux.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: sin benchmarks publicados, no se puede cuantificar; con 0,8B de parametros y cuantizacion de 8 bits es previsible una fidelidad inferior a modelos mayores en tareas de conocimiento.
- Idiomas: solo se declaran ingles y chino (y la etiqueta "multilingual"); el soporte en castellano no esta documentado.
- Contexto: la ventana de hasta 262.144 tokens es una declaracion de la model card sin mediciones publicadas de degradacion en contextos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE para atribuciones de terceros y la relacion "finetune" con el modelo base.
- Atestacion post-cuantica y verificacion on-chain: la model card menciona estos servicios para nodos Lux Network, pero no describe el protocolo ni su disponibilidad.
- Recuento de parametros: Hugging Face advierte que el recuento no esta verificado; el tamano de pesos y los requisitos de memoria se basan en el tamano del repositorio.
- Disponibilidad: descargas y likes a cero en la fecha de publicacion, lo que indica una edicion muy reciente y sin validacion comunitaria.
- Runtime: dependencia de MLX, lo que limita el despliegue a hardware Apple Silicon en la practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luxfi/zen6-nano-mlx
- Modelo base canonico: https://huggingface.co/zenlm/zen6-nano-mlx
- Licencia: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/LICENSE
- Notice: https://huggingface.co/zenlm/zen6-nano-mlx/raw/main/NOTICE
- Lux Network: https://lux.network
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zen LM: https://zenlm.io
- Zoo Network: https://zoo.network
