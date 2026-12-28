# marinarosa/pasqualina-b2-230m

## Resumen
Pasqualina B2 230M es un modelo de generacion de texto afinado por Marina Rosa (usuario de Hugging Face `marinarosa`) sobre la base `LiquidAI/LFM2.5-230M`, orientado a la correccion gramatical y idiomatica del ingles americano con el minimo numero de ediciones posible. Su tarea es concreta: reescribir textos de hablantes no nativos (con especial atencion a calcos del portugues al ingles) hacia un ingles americano natural, devolviendo la frase literal cuando ya es correcta para evitar sobreediciones.

El modelo tiene 229.693.184 parametros (~439 MB en BF16) y se distribuye con el pipeline `text-generation` en la libreria `transformers` (version >= 5.0). Segun el autor, es 17 veces mas pequeno, 10,4 veces mas rapido en latencia P50 y 6,8 veces mas barato de servir en una NVIDIA L4 que la version anterior de 4B del proyecto. Existe tambien una referencia de mayor capacidad (`pasqualina-b2-4b`) y una version posterior (`pasqualina-1.2`).

Es relevante porque combina un modelo pequeno (230M) con una receta de entrenamiento en dos fases (SFT y DPO on-policy) que prioriza la precision sobre el recall: penaliza falsos positivos en texto limpio y mantiene ediciones medias cercanas a las de referencia humana (distancia de edicion media 1,42 frente a 1,36 del gold). La licencia es solo de investigacion, lo que limita su uso en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (familia `lfm2` de LiquidAI; detalles internos no disponibles) |
| Parametros totales | 229.693.184 (~230M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (principal); exportaciones GGUF F16, Q8_0 y Q4_K_M; ONNX fp16, q8, q4 y q4f32 |
| Idiomas soportados | en, pt |
| Licencia | research-only (pesos); base: LFM Open License v1.0 |
| Formato de pesos | safetensors (repo de 0,5 GB); tambien GGUF y ONNX |

## Arquitectura y entrenamiento
El modelo parte de `LiquidAI/LFM2.5-230M` y se afina con ajuste completo (full fine-tuning) en dos fases documentadas. La Track A es un SFT sobre 32.000 pares, con un 25 % de ejemplos de identidad (texto limpio que debe devolverse sin cambios), tasa de aprendizaje `5e-5`, 2 epocas, precision BF16 y perdida calculada solo sobre la completacion (completion-only loss). La Track B2 incorpora una fase de mineria on-policy: se extraen los falsos positivos, sobreediciones y ediciones incorrectas generados de forma codiciosa por el propio checkpoint de Track A sobre conjuntos de entrenamiento libres de fuga respecto a las evaluaciones.

Sobre esos datos se aplica un entrenamiento combinado de DPO y SFT con `loss_type=[sigmoid, sft]`, pesos `[1.0, 0.5]`, `beta=0.2`, tasa de aprendizaje `2e-6`, 1 epoca y `precompute_ref_log_probs=True`. El autor recomienda decodificacion determinista (`do_sample=False`) con `repetition_penalty=1.0`, ya que penalizaciones mayores (como el 1.05 por defecto de LFM2.5) penalizan la copia de tokens de entrada y aumentan las ediciones no deseadas en texto limpio.

## Capacidades
- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`) y mensaje de sistema para instruir la edicion.
- Correccion gramatical y de estilo en ingles americano con edicion minima.
- Preservacion de texto: devuelve la frase literal si ya es ingles natural.
- Tratamiento especifico de calcos del portugues al ingles (`portuguese-english-calques`).
- Modo de edicion controlada: el system prompt define la tarea (editar con los minimos cambios o devolver verbatim).
- Soporte multilingue limitado a en y pt.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido; no disponibles.

## Casos de uso
- Revision de textos de investigadores brasileiros: el modelo reescribe abstracts o correos academicos hacia ingles americano natural manteniendo la intencion original, con una media de edicion muy baja (1,42 ediciones por frase), crucial para no alterar terminologia tecnica.
- Correccion de documentacion tecnica y README en repositorios: al devolver texto limpio verbatim, puede integrarse en pre-commit hooks o linters de redaccion sin riesgo de reescrituras intrusivas en codigo o URLs.
- Mejora de mensajes en foros y soporte tecnico: reescribir tickets de usuarios lusofonos para agentes angloparlantes, manteniendo el contenido semantico y corrigiendo calcos idiomaticos.
- Edicion asistida en sistemas de gestion de contenidos: sugerir ediciones minimas a articulos escritos por autores no nativos antes de publicar, mostrandose como propuesta con aprobacion humana.
- Prototipado de herramientas de feedback educativo: generar correcciones explicables por difuminado de ediciones, gracias a la baja tasa de falsos positivos en texto limpio (4,83 % en 1.200 frases).
- Evaluacion comparativa de GEC (grammatical error correction): uso como baseline o ablated system en investigacion sobre CoNLL-14, W&I, FCE y calques PT-EN.
- Despliegue economico en entornos de investigacion con GPU pequena (NVIDIA L4) para servir la funcionalidad de GEC en un coste por token muy bajo (~30.568 tok/s en modo batch).

## Benchmarks y rendimiento
Resultados publicados por el autor sobre cortes compatibles con ingles americano, medidos en NVIDIA L4 con vLLM 0.35.0:

| Modelo | Params | CoNLL-14 F0.5 (P / R) | W&I F0.5 | FCE PT-L1 F0.5 | PT-EN calque F0.5 | Clean FPR | LOCNESS 0-edit FPR | P50 / P95 (L4) | Batched tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Zero-shot LFM2.5-230M | 230M | 29,54 (43,9 / 12,8) | 20,15 | 20,31 | 36,59 | 6,67 % | 19,58 % | 79,1 / 132,4 ms | 40.801 |
| Track A: 230M SFT (`lr=5e-5`) | 230M | 51,17 (59,2 / 33,2) | 42,30 | 48,46 | 86,03 | 6,50 % | 16,84 % | 83,5 / 136,6 ms | 31.601 |
| Track B2: 230M on-policy DPO+SFT | 230M | 52,36 (64,1 / 30,2) | 42,48 | 48,71 | 89,34 | 4,83 % | 13,26 % | 83,3 / 136,7 ms | 30.568 |
| Track B2: 4B reference | 4B | 57,83 (63,6 / 42,5) | 51,71 | 57,24 | 91,78 | 3,58 % | 14,11 % | 869,5 / 1.502,9 ms | 4.520 |

Notas adicionales publicadas:
- Intervalo de confianza al 95 % de PT-EN calque: `[85,53, 93,21]`; distancia de edicion media 1,42 frente a 1,36 del gold.
- CoNLL-14 con IC 95 %: `[49,19, 55,42]`; contradiccion NLI > 0,5: 0,53 %.
- Clean FPR (1.200 frases): 58/1.200 (4,83 %, Wilson IC `[3,76 %, 6,20 %]`); contradiccion NLI > 0,5: 0,08 %.
- Puntuaciones sin filtrar: CoNLL-14 52,14; W&I 42,38; FCE PT-L1 48,27.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,5 GB en BF16 (~439 MB de pesos) mas overhead de KV cache y activaciones; puede ejecutarse en CPU.
- GPU recomendadas: NVIDIA L4 (referencia usada por el autor para las mediciones de latencia y throughput).
- Compatibilidad con GPU consumer: si, cabe en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, y en CPU.
- Opciones de despliegue: `transformers >= 5.0` con `AutoModelForCausalLM` y plantilla de chat; vLLM 0.35.0 (referencia de benchmarks); GGUF con llama.cpp y Ollama; ONNX con `onnxruntime-genai` (exportaciones fp16, q8, q4, q4f32).
- Latencia y throughput: sobre NVIDIA L4, P50 de 83,3 ms y P95 de 136,7 ms por peticion; ~30.568 tok/s en modo batch para Track B2 (frente a 4.520 tok/s del modelo 4B).

## Comparativa con modelos similares

| Modelo | Params | CoNLL-14 F0.5 | PT-EN calque F0.5 | Clean FPR | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Pasqualina B2 230M (este) | 230M | 52,36 | 89,34 | 4,83 % | research-only | HF + GGUF + ONNX + 4B ref |
| LFM2.5-230M zero-shot | 230M | 29,54 | 36,59 | 6,67 % | LFM Open License v1.0 | HF (base) |
| Pasqualina B2 4B | 4B | 57,83 | 91,78 | 3,58 % | research-only | HF + GGUF |

Frente a modelos GEC generalistas tipo T5, BART o mT5 fine-tuned, no se dispone en la informacion proporcionada de resultados comparables; solo se reporta la comparativa interna del proyecto (zero-shot LFM2.5-230M, Track A, Track B2 y la referencia de 4B).

## Limitaciones y advertencias
- Licencia research-only: los datos de entrenamiento incluyen W&I+LOCNESS y FCE, con licencias no comerciales de investigacion, por lo que los pesos no pueden usarse en produccion comercial sin permiso.
- La licencia de la base `LiquidAI/LFM2.5-230M` es LFM Open License v1.0 (gratuita para investigacion y para entidades comerciales con ingresos anuales inferiores a 10 millones de dolares); requiere verificacion si se usa en un entorno comercial.
- Riesgo de alucinacion y sobreedicion en texto limpio: el autor reporta 4,83 % de falsos positivos en frases limpias, y recomienda no aplicar cambios automaticamente en textos legales, medicos, financieros, de compliance, codigo, URLs o escritura creativa deliberada sin revision humana.
- Decodificacion: si se aplica `repetition_penalty` mayor que 1,0 (como el 1,05 por defecto de LFM2.5), aumentan las ediciones no deseadas sobre texto limpio; debe mantenerse `repetition_penalty=1.0` y `do_sample=False`.
- Idioma: solo en y pt; se documenta el ingles americano como objetivo. No se manejan variedades del ingles britanico ni otros idiomas.
- Contexto: el autor no documenta la longitud de contexto, aunque el modo de uso ejemplo usa `max_new_tokens=256`.
- Modelo pequeno (230M): en tareas GEC generalistas (W&I F0.5 42,48) queda por detras de la referencia 4B (51,71), por lo que ciertas correcciones complejas pueden ser menos precisas.
- Sesgos: no se documenta un analisis de sesgos en la informacion disponible.

## Enlaces
- Hugging Face (modelo principal): https://huggingface.co/marinarosa/pasqualina-b2-230m
- Exportaciones GGUF (F16, Q8_0, Q4_K_M): https://huggingface.co/marinarosa/pasqualina-b2-230m-GGUF
- Exportaciones ONNX (`onnxruntime-genai`: fp16, q8, q4, q4f32): https://huggingface.co/marinarosa/pasqualina-b2-230m-ONNX
- Referencia 4B: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Version posterior Pasqualina 1.2: https://huggingface.co/marinarosa/pasqualina-1.2
- GGUF de Pasqualina 1.2: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Codigo, informes y metricas (GitHub): https://github.com/amphetamarina/pasqualina-b2
- Repositorio proyecto Pasqualina 1 (citado en BibTeX): https://github.com/amphetamarina/pasqualina-1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
