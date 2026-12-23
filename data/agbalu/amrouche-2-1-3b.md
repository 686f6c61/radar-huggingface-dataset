# agbalu/Amrouche-2-1.3B

## Resumen

Amrouche-2-1.3B es un modelo de traduccion automatica bidireccional de 1.370.638.336 parametros desarrollado por agbalu, especializado en kabyle (taqbaylit, codigo `kab_Latn`) y con soporte para ingles (`eng_Latn`), frances (`fra_Latn`) y arabe estandar moderno (`arb_Arab`). Se obtiene mediante ajuste fino de `facebook/nllb-200-distilled-1.3B` sobre 544.965 pares de frases paralelas verificadas del corpus AGBALU, cubriendo las seis direcciones de traduccion entre kabyle y las tres lenguas puente.

El modelo aborda el problema de la traduccion de una lengua de bajos recursos como el kabyle, donde los modelos multilingues genericos rinden de forma pobre. Frente a la version anterior (Amrouche-1.3B), que recortaba la tabla de embeddings a 52.209 tokens, esta segunda version conserva el vocabulario SentencePiece completo de 256.206 tokens, lo que elimina sustituciones `<unk>` en vocabulario no visto y mantiene compatibilidad directa con `M2M100ForConditionalGeneration`, CTranslate2 y ONNX.

La relevancia actual radica en que mejora a la base NLLB-1.3B en las seis direcciones evaluadas sobre FLORES+ devtest, con una ganancia media de +2.92 chrF++ y +14,2 % relativo en BLEU, y ofrece versiones cuantizadas en int8 con latencias de CPU del orden de 205,6 ms por frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100, derivado de NLLB-200 distilled 1.3B) |
| Parametros totales | 1.370.638.336 (1,37B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (via CTranslate2); BF16 en pesos originales |
| Idiomas soportados | kab (kabyle, `kab_Latn`), en (`eng_Latn`), fr (`fra_Latn`), ar (`arb_Arab`) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; comercial con acuerdo aparte) |
| Formato de pesos | safetensors (repo de 2,8 GB); tambien CTranslate2 int8 y ONNX |

## Arquitectura y entrenamiento

Amrouche-2-1.3B es un transformer encoder-decoder de la familia M2M100, inicializado desde `facebook/nllb-200-distilled-1.3B` y ajustado sobre 544.965 pares de frases paralelas verificadas del corpus AGBALU. Conserva la tabla de embeddings completa de 256.206 tokens del vocabulario SentencePiece original, lo que permite mantener compatibilidad con los runtimes estandar (`M2M100ForConditionalGeneration`, CTranslate2, ONNX) y evitar tokens `<unk>` en vocabulario fuera del dominio de entrenamiento. El modelo es bidireccional y cubre seis direcciones: kab→eng, kab→fra, eng→kab, kab→arb, fra→kab y arb→kab.

No se dispone de informacion detallada sobre la composicion del dataset de entrenamiento, el numero total de tokens procesados, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card tampoco detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Las ganancias reportadas se concentran en la generacion hacia kabyle, lo que sugiere que el ajuste fino incide especialmente en la direccion de salida hacia la lengua de bajos recursos.

## Capacidades

- Traduccion automatica bidireccional entre kabyle y ingles, frances y arabe estandar moderno (seis direcciones).
- Generacion de texto condicionada a la tarea de traduccion (`text2text-generation`).
- Manejo del vocabulario completo de 256.206 tokens sin sustituciones `<unk>` en vocabulario no visto.
- Compatibilidad con `M2M100ForConditionalGeneration`, CTranslate2 y ONNX para despliegue.
- Soporte de cuantizacion int8 con perdida minima de calidad (-0,14 chrF++ en la version 1.3B-CT2-int8).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion oficial y administrativa hacia kabyle: el modelo permite generar versiones en taqbaylit de textos en frances, ingles o arabe con calidad medida en FLORES+ (33-35 chrF++ en direcciones hacia kabyle), adecuado para materiales institucionales de bajo volumen.
- Localizacion de interfaces y contenidos web: con la version CTranslate2 int8 (1,38 GB, 205,6 ms por frase en CPU) se puede integrar en pipelines de traduccion por lotes sin GPU, sirviendo paginas o cadenas de interfaz en kabyle.
- Subtitulado y traduccion de contenido audiovisual: la direccion kab→eng y kab→fra alcanza 47,78 y 44,64 chrF++ respectivamente, lo que permite traducir transcripciones en kabyle a lenguas mayoritarias para difusion internacional.
- Preservacion y digitalizacion de patrimonio linguistico: el modelo facilita la traduccion de corpus orales y escritos en kabyle a ingles o frances para su catalogacion en archivos y proyectos de investigacion.
- Herramientas educativas de aprendizaje de kabyle: la direccion eng→kab (35,26 chrF++) y fra→kab (33,53 chrF++) sirve para generar ejercicios, glosarios y materiales didacticos bilingues.
- Traduccion en entornos sin GPU: la version int8 en CTranslate2 con 205,6 ms por frase en CPU y 7,1x de aceleracion sobre PyTorch permite desplegar el modelo en servidores modestos o dispositivos edge para servicios comunitarios.
- Investigacion en traduccion de bajos recursos: el modelo sirve como linea base reproducible (con evaluacion en FLORES+ devtest y un split gold de 868 pares) para experimentos de ajuste fino y comparacion de tecnicas en lenguas amaziges.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FLORES+ devtest (1.012 frases por direccion), medidos con `sacrebleu` (chrF++ con orden de palabra 2 y BLEU con tokenizacion 13a) frente a la referencia `kab_Latn` corregida ortograficamente. Todos los valores tienen `verified: false`.

| Direccion | chrF++ (Base → Amrouche-2-1.3B) | BLEU (Base → Amrouche-2-1.3B) | Ganancia relativa BLEU |
|---|---|---|---|
| kab → eng | 44,60 → 47,78 (+3,18) | 23,06 → 25,81 | +11,9 % |
| kab → fra | 42,00 → 44,64 (+2,64) | 19,46 → 21,68 | +11,4 % |
| eng → kab | 31,53 → 35,26 (+3,73) | 7,74 → 9,90 | +27,9 % |
| kab → arb | 33,78 → 34,98 (+1,20) | 9,64 → 10,19 | +5,7 % |
| fra → kab | 30,21 → 33,53 (+3,32) | 6,33 → 7,65 | +20,9 % |
| arb → kab | 29,69 → 33,13 (+3,44) | 6,24 → 7,54 | +20,8 % |
| Macro 6 direcciones | 35,30 → 38,22 (+2,92) | 12,08 → 13,80 | +14,2 % |

Adicionalmente, sobre el split gold de test reservado (868 pares de frases), el modelo alcanza 52,31 chrF++ macro y 31,99 BLEU macro. La version cuantizada Amrouche-2-1.3B-CT2-int8 presenta una perdida de -0,14 chrF++ respecto al modelo en BF16.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,8 GB para los pesos, mas overhead de activaciones y KV cache (estimacion orientativa; no se publican cifras exactas).
- VRAM estimada en int8 (CTranslate2): 1,38 GB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para BF16 (por ejemplo, RTX 3060, RTX 4060, T4); para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en BF16; en int8 el requisito baja a unos 2 GB.
- Opciones de despliegue: PyTorch/Transformers (`M2M100ForConditionalGeneration`), CTranslate2 (versiones int8 oficiales), ONNX Runtime, y servidores de inferencia compatibles con modelos seq2seq de Transformers.
- Latencia y throughput: 205,6 ms por frase en CPU con la version CT2-int8 (7,1x de aceleracion sobre PyTorch); la version 600M-CT2-int8 alcanza 155,0 ms por frase en CPU (4,9x sobre PyTorch). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro chrF++ FLORES+ devtest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amrouche-2-1.3B | 1,37B | No disponible | 38,22 | agbalu-community-model-1.0 (no comercial; comercial con acuerdo) | Hugging Face |
| facebook/nllb-200-distilled-1.3B (base) | 1,3B | No disponible | 35,30 (en las mismas seis direcciones) | CC-BY-NC-4.0 | Hugging Face |
| Amrouche-2-600M | 615M | No disponible | No disponible en la informacion proporcionada | agbalu-community-model-1.0 | Hugging Face |
| Amrouche-1.3B | 1,3B | No disponible | No disponible en la informacion proporcionada | agbalu-community-model-1.0 | Hugging Face |

La comparativa con otros modelos multilingues de traduccion (por ejemplo, M2M-100 original o NLLB-200 completo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no comercial por defecto: el uso en empresa, servicios de pago, trabajo para clientes y salidas monetizadas requiere un acuerdo comercial separado con el autor.
- Restriccion upstream: los pesos derivados de NLLB siguen sujetos a CC-BY-NC-4.0; un acuerdo comercial con agbalu no autoriza por si solo el uso comercial de esos pesos sin permiso del titular de derechos upstream.
- Cobertura linguistica limitada a cuatro idiomas (kab, en, fr, ar); no hay soporte documentado para otras lenguas amaziges ni para variantes del arabe distintas del estandar moderno.
- Calidad asimetrica: las direcciones hacia kabyle tienen BLEU bajo en terminos absolutos (7,54-9,90), por lo que la salida hacia kabyle puede requerir revision humana en contextos sensibles.
- Riesgo de alucinacion y de traducciones incorrectas en dominios alejados del corpus de entrenamiento (544.965 pares paralelos), especialmente en terminologia tecnica o juridica.
- Resultados de benchmarks no verificados (`verified: false`) y evaluados sobre una referencia kabyle corregida ortograficamente, lo que puede no reflejar el rendimiento frente a texto kabyle sin normalizar.
- Longitud de contexto no documentada; el modelo esta orientado a traduccion frase a frase y no a documentos largos con coherencia discursiva.
- Sesgos no documentados: no se publica analisis de sesgos ni de comportamiento en contenido sensible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Amrouche-2-1.3B
- Licencia del modelo: https://huggingface.co/agbalu/Amrouche-2-1.3B/blob/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-1.3B
- Version anterior: https://huggingface.co/agbalu/Amrouche-1.3B
- Version ligera: https://huggingface.co/agbalu/Amrouche-2-600M
- Version cuantizada int8 (1.3B): https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8
- Version cuantizada int8 (600M): https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
