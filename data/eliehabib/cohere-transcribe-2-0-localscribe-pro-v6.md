# eliehabib/cohere-transcribe-2.0-localscribe-pro-v6

## Resumen

Local Scribe Pro (v6) es un paquete de reconocimiento automático del habla (ASR) preparado para Apple Silicon y Metal, derivado del modelo `CohereLabs/cohere-transcribe-2.0` bajo licencia Apache 2.0. Lo publica el usuario `eliehabib` como componente del proyecto Local Scribe y está pensado para transcripción local con marcas temporales a nivel de palabra y soporte de cambio de idioma (code-switching), con especial atención al árabe y a pares bilingües árabe-inglés.

El bundle ocupa 870 MB (`weights.bin`, `index.json`, `vocab.json` y cabeceras de alineación `align/`) y conserva los 1.888 tensores no-decoder del encoder/frontend y las cabeceras CTC de alineación de palabras idénticas bit a bit respecto a Pro v4. Sobre esa base se ha entrenado una época de LoRA en el decoder (`r=32`) con anclaje KL y calibración del embedding `<|unklang|>`, además de 1.400 pares bilingües conformer-encoded.

La relevancia de esta versión está en la corrección de defectos de entrenamiento de Pro v5: elimina las clips con triple espacio literal y las inversiones cronológicas de frases bilingües, y reduce el WER bilingüe conjunto en la mayoría de pares. Soporta 14 idiomas y mantiene las 72 puertas de validación oficiales sobre FLEURS más el conjunto de publicación en árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de transcripción con frontend y cabeceras CTC de alineación de palabras (`align/`); detalles de capas no disponibles |
| Parametros totales | No disponible (bundle de 870 MB en `weights.bin`; 1.888 tensores no-decoder y LoRA de decoder `r=32`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (bundle empaquetado para Apple Silicon/Metal, formato propio `weights.bin`) |
| Idiomas soportados | ar, en, fr, de, es, it, pt, nl, pl, el, vi, zh, ja, ko (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` (formato propio de Local Scribe); adapter LoRA opcional en `context_lora/{adapter.json,adapter.bin}` |

## Arquitectura y entrenamiento

El modelo parte de `CohereLabs/cohere-transcribe-2.0` y mantiene intactos el encoder, el frontend y las cabeceras CTC de alineación de palabras de Pro v4, lo que preserva la capacidad de emitir marcas temporales a nivel de palabra. El ajuste se concentra en el decoder mediante LoRA con rango 32 y anclaje KL, junto con una calibración del embedding `<|unklang|>` para el modo Auto, orientada a clips cortos en árabe. Se añadió además un sidecar opcional de Context LoRA (14,4 MB) que implementa la etiqueta `<|clean|>` nativa y sesgo de contexto bilingüe inglés-árabe, vinculado al SHA-256 de `weights.bin`.

Los datos de calibración incluyen `google/fleurs` (14 idiomas, clips cortos y completos balanceados, CC-BY-4.0), AMI Meeting Corpus (solo reuniones de entrenamiento disjuntas, CC-BY-4.0), `marioraafat10/arzen-clean` (split de entrenamiento, CC-BY-SA-4.0), y de forma heredada de Pro v4: `espnet/yodas`, `facebook/omnilingual-asr-corpus` e `ismaeeelxd/Egyptian-Arabic-Lectures`. Se entrenó una época con 1.400 pares multi-frase simétricos bilingües (`ar+en`, `en+ar`, `ar+eu`, `eu+ar`, `en+eu`, `eu+en`, `en+as`, `ar+ar`) codificados con conformer, tokenizados una sola vez como cadenas únicas.

## Capacidades

- Reconocimiento automático del habla en 14 idiomas: árabe, inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, vietnamita, chino, japonés y coreano.
- Cambio de idioma (code-switching) en el mismo audio, con pares bilingües árabe-inglés como foco principal.
- Marcas temporales a nivel de palabra mediante las cabeceras CTC de alineación (`align/`).
- Modo Auto con la etiqueta `<|unklang|>` para detección de idioma en clips cortos.
- Sidecar opcional de Context LoRA con la etiqueta `<|clean|>` y sesgo de contexto bilingüe EN/AR.
- Optimizado para inferencia local en Apple Silicon con Metal.
- No disponible: soporte de tool calling, capacidades de agente, razonamiento multi-paso, visión o audio generativo.

## Casos de uso

- Transcripción local en Mac: el bundle está empaquetado para Apple Silicon y Metal, de modo que se puede ejecutar ASR sin enviar audio a la nube, con marcas temporales de palabra útiles para subtitulado.
- Subtitulado y transcripción de reuniones bilingües: los pares árabe-inglés entrenados (incluidas reuniones AMI) permiten manejar clips donde el hablante alterna entre ambos idiomas sin segmentar manualmente.
- Actas de reuniones: el entrenamiento con AMI Meeting Corpus (solo reuniones de entrenamiento, excluyendo test) apunta a transcripción de habla conversacional con pausas y turnos cortos.
- Sesgo de contexto en dominios concretos: el sidecar de Context LoRA bilingüe EN/AR permite incorporar vocabulario específico (nombres propios, términos técnicos) sin reentrenar el modelo base.
- Anotación de corpus para investigación: las cabeceras CTC de alineación producen timestamps por palabra que sirven para construir datasets de ASR con alineaciones verificables.
- Dictado en múltiples idiomas: con 14 idiomas y modo Auto (`<|unklang|>`), se puede usar en aplicaciones de dictado que cambian de idioma entre sesiones.
- Transcripción de contenido en árabe dialectal y lecturas: los datos heredados de `arzen-clean` y `Egyptian-Arabic-Lectures` cubren árabe con variantes dialectales.

## Benchmarks y rendimiento

| Metrica (modo Auto salvo indicacion) | Pro v4 | Pro v5 | Pro v6 |
|---|---:|---:|---:|
| Clips con triple espacio literal (1.974 replay + 2.788 release) | 0 | 35 | 0 |
| Inversiones cronologicas de frases bilingues (1.974 replay) | 0 | 16 | 0 |
| WER bilingue conjunto `en_ar` / `xx_ar` / `ar_xx` | 12,72% / 12,13% / 18,22% | 28,91% / 17,41% / 17,23% | 13,97% / 12,74% / 13,04% |
| WER bilingue conjunto `ami_eu` / `ami_as` / `ami_ar` | 43,61% / 53,69% / 33,28% | 44,70% / 50,35% / 27,07% | 21,09% / 35,89% / 24,59% |
| Arabe espurio en turnos cortos de ingles no vistos (AMI TS3007, 514 clips) | 159/514 (30,93%) | 6/514 (1,17%) | 6/514 (1,17%) |
| Arabe conversacional corto conservado (Casablanca, 354 clips) | 351/354 (99,2%) | 351/354 (99,2%) | 350/354 (98,9%) |
| Puertas oficiales FLEURS 14 idiomas + release arabe | 72/72 | 72/72 | 72/72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; las metricas recogidas son de ASR y de control de defectos del propio autor.

## Requisitos de hardware

- Bundle de 870 MB en disco, mas el sidecar de Context LoRA de 14,4 MB si se usa.
- Inferencia prevista en Apple Silicon con Metal; no se indican requisitos de VRAM ni de modelos de GPU concretos (A100, H100, RTX 4090 no disponibles).
- No se especifica si cabe en GPU de consumo; el empaquetado apunta a Mac con GPU integrada Apple Silicon.
- Opciones de despliegue: paquete propio de Local Scribe (`weights.bin` + `index.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Local Scribe Pro v6 | No disponible (bundle 870 MB) | No disponible | Apache 2.0 | Hugging Face, proyecto Local Scribe |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Local Scribe Pro v5 | No disponible (mismo bundle 870 MB) | No disponible | Apache 2.0 | Derivado interno del mismo autor |
| Local Scribe Pro v4 | No disponible (mismo bundle 870 MB) | No disponible | Apache 2.0 | Derivado interno del mismo autor |

No se dispone de datos de modelos alternativos de ASR fuera de la familia Local Scribe y del modelo base Cohere; no disponible para comparaciones mas amplias.

## Limitaciones y advertencias

- Es un modelo de ASR: no genera texto libre, no ejecuta tool calling ni razonamiento multi-paso.
- El WER bilingüe en pares `ami_*` sigue siendo alto (21,09% en `ami_eu`, 35,89% en `ami_as`, 24,59% en `ami_ar`), por lo que el code-switching en audio real de reuniones sigue siendo propenso a errores.
- En turnos cortos de inglés no vistos (AMI TS3007) persiste la emisión de árabe espurio en 6 de 514 clips (1,17%); en v4 eran 159 de 514.
- La retención de árabe conversacional corto (Casablanca) baja ligeramente de 99,2% a 98,9% en v6.
- No se publican métricas de sesgo demográfico ni de robustez ante ruido fuera de los conjuntos citados.
- Licencia Apache 2.0 del modelo base y del bundle permite uso comercial, pero los datasets de entrenamiento tienen licencias propias: FLEURS y AMI son CC-BY-4.0 y `arzen-clean` es CC-BY-SA-4.0, por lo que el compartir derivados puede arrastrar obligaciones de atribución y share-alike del dataset CC-BY-SA.
- El sidecar de Context LoRA está vinculado al SHA-256 de `weights.bin`; sustituir los pesos invalida el adapter.
- No hay informacion sobre longitudes de audio maxima ni sobre segmentacion recomendada.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-v6
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Proyecto Local Scribe: https://localscribe.app
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- Dataset `marioraafat10/arzen-clean`: https://huggingface.co/datasets/marioraafat10/arzen-clean
- Dataset `espnet/yodas`: https://huggingface.co/datasets/espnet/yodas
- Dataset `facebook/omnilingual-asr-corpus`: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Dataset `ismaeeelxd/Egyptian-Arabic-Lectures`: https://huggingface.co/datasets/ismaeeelxd/Egyptian-Arabic-Lectures
