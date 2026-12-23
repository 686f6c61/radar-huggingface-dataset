# agbalu/Amrouche-2-600M

## Resumen

Amrouche-2-600M es un modelo de traducción automática bidireccional de 615.073.792 parámetros desarrollado por agbalu, especializado en la lengua cabilia (taqbaylit, `kab_Latn`) y con soporte para inglés (`eng_Latn`), francés (`fra_Latn`) y árabe estándar moderno (`arb_Arab`). Está afinado a partir de `facebook/nllb-200-distilled-600M` sobre 544.965 pares de frases paralelas verificadas del corpus AƔBALU.

El modelo resuelve un problema clásico de las lenguas de bajos recursos: la cabilia cuenta con muy pocos datos paralelos de calidad y los modelos multilingües genéricos rinden de forma pobre en ella. Amrouche-2-600M supera al NLLB-600M base en las seis direcciones de traducción evaluadas en FLORES+ `devtest`, con una ganancia macro de +3,91 chrF++ y +20,7% relativo en BLEU.

Es relevante porque conserva el vocabulario SentencePiece completo de 256.206 tokens (evitando sustituciones `<unk>` en préstamos y entidades no vistas), mantiene compatibilidad directa con pipelines estándar de Hugging Face, CTranslate2 y ONNX, y ofrece una variante cuantizada int8 de 622,6 MB para entornos sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (m2m_100, derivado de NLLB-200 distilled 600M) |
| Parámetros totales | 615.073.792 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (release CTranslate2: Amrouche-2-600M-CT2-int8) |
| Idiomas soportados | kab (cabilio, `kab_Latn`), en (`eng_Latn`), fr (`fra_Latn`), ar (`arb_Arab`) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso comercial requiere acuerdo aparte) |
| Formato de pesos | safetensors (repo de 1,3 GB); versión CT2 int8 de 622,6 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura m2m_100 de NLLB-200, un transformer encoder-decoder con vocabulario SentencePiece de 256.206 tokens que se mantiene íntegro. Se ha afinado desde `facebook/nllb-200-distilled-600M` sobre 544.965 pares de frases paralelas verificadas procedentes del corpus AƔBALU, cubriendo las seis direcciones entre cabilio, inglés, francés y árabe estándar moderno.

La decisión técnica destacable es la preservación del vocabulario completo, en contraste con modelos históricos que recortaban el vocabulario para reducir tamaño: esto evita `<unk>` en préstamos y entidades no vistas y mantiene compatibilidad directa con `transformers`, CTranslate2 y ONNX. No se detalla en la información disponible si hubo RLHF, DPO u otras fases de alineación, ni el número total de tokens de entrenamiento.

## Capacidades

- Traducción automática bidireccional en seis direcciones: kab→eng, kab→fra, eng→kab, fra→kab, arb→kab y kab→arb.
- Generación texto-a-texto (`text2text-generation`) mediante pipeline de traducción de `transformers`.
- Manejo de préstamos y entidades no vistas sin sustituciones `<unk>` gracias al vocabulario completo de 256.206 tokens.
- Compatibilidad con CTranslate2 y ONNX para despliegue en CPU y entornos de bajos recursos.
- Capacidad multilingüe limitada a los cuatro idiomas declarados (kab, en, fr, ar); no se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Traducción de documentación administrativa y educativa al cabilio: el modelo traduce textos en francés o árabe estándar hacia `kab_Latn` con 31,67 y 31,06 chrF++ respectivamente en FLORES+ `devtest`, suficiente para borradores que un hablante nativo revisa.
- Localización de interfaces y contenidos web: integrado como pipeline de traducción en `transformers`, permite generar versiones en cabilio de menús, avisos y textos cortos desde inglés o francés con latencia baja en CPU usando la variante int8 (155 ms por frase).
- Subtitulado y transcripción multilingüe en comunidades bereberes: la dirección kab→eng (42,53 chrF++ / 20,35 BLEU) y kab→fra (39,95 / 17,21) son las de mejor calidad y sirven para volcar contenido oral transcrito en cabilio a idiomas mayoritarios.
- Preservación y digitalización de corpus: el modelo permite alinear y traducir material histórico en cabilio hacia francés o árabe para su catalogación, aprovechando que no genera `<unk>` en préstamos.
- Servicios de atención ciudadana en zonas de habla cabilia: despliegue en microservicios CPU-only con la versión CTranslate2 int8 (622,6 MB) para traducir consultas entrantes en cabilio a francés o árabe y respuestas en sentido inverso.
- Investigación en lenguas de bajos recursos: como baseline afinado y reproducible sobre FLORES+ con métricas declaradas (chrF++ y BLEU por dirección), útil para comparar técnicas de aumento de datos o ajuste fino en bereber.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre FLORES+ `devtest` (1.012 frases por dirección, 6.072 en total), con `sacrebleu` 2.6.0 (chrF++ con orden de palabra 2 y BLEU con tokenización `13a`), frente a la referencia `kab_Latn` corregida ortográficamente:

| Dirección | NLLB-600M base (chrF++ / BLEU) | Amrouche-2-600M Hub Balanced (chrF++ / BLEU) | Ganancia relativa BLEU |
|---|---|---|---|
| kab → eng | 39,53 / 17,82 | 42,53 / 20,35 | +14,2% |
| kab → fra | 37,38 / 15,20 | 39,95 / 17,21 | +13,2% |
| eng → kab | 27,51 / 5,90 | 33,24 / 8,56 | +45,1% |
| fra → kab | 26,18 / 4,51 | 31,67 / 6,67 | +47,9% |
| arb → kab | 25,74 / 4,67 | 31,06 / 6,51 | +39,4% |
| kab → arb | 29,49 / 7,05 | 30,83 / 7,22 | +2,4% |
| Macro 6 direcciones | 30,97 / 9,19 | 34,88 / 11,09 | +20,7% |

Resultados en particiones de test gold retenidas (`test.arrow`, pares humanos descontaminados):

| Partición | Soporte | chrF++ | chrF++ normalizado | BLEU |
|---|---|---|---|---|
| Panel de test retenido (`panel_test_384`) | 384 frases (64/dirección) | 50,73 | no disponible | 30,75 |
| Test completo | 868 frases | 48,58 | no disponible | 27,98 |

El autor declara además más del doble de velocidad de generación y menos de la mitad de huella en disco y memoria frente a Amrouche-2-1.3B (1,23 GB frente a 2,74 GB). La variante CT2 int8 presenta una latencia de 155 ms por frase en CPU, 4,9× más rápida, con un delta de cuantización inferior a 0,15 chrF++.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB en fp32 (615M parámetros) y aproximadamente 1,3 GB en fp16/bf16; la variante int8 de CTranslate2 ocupa 622,6 MB en disco y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, RTX 4060, T4); en A100 o H100 el modelo queda infrautilizado por su tamaño reducido.
- Cabe en GPU de consumo: sí, en cualquier tarjeta con 4 GB o más; también en CPU-only mediante la release int8.
- Opciones de despliegue: `transformers` (pipeline de traducción), CTranslate2 (release oficial int8), ONNX Runtime.
- Latencia y throughput: 155 ms por frase en CPU con la versión CT2 int8; más del doble de throughput que Amrouche-2-1.3B según el autor. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES+ macro chrF++ / BLEU (6 dir.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amrouche-2-600M | 615M | no disponible | 34,88 / 11,09 | agbalu-community-model-1.0 (no comercial) | Hugging Face |
| facebook/nllb-200-distilled-600M | 600M | no disponible | 30,97 / 9,19 | CC-BY-NC-4.0 | Hugging Face |
| Amrouche-2-1.3B | no disponible | no disponible | no disponible | agbalu-community-model-1.0 | Hugging Face |
| Amrouche-2-600M-CT2-int8 | 615M (int8) | no disponible | delta < 0,15 chrF++ respecto al nativo | agbalu-community-model-1.0 | Hugging Face |

Frente a NLLB-200 distilled 600M, la mejora es de +3,91 chrF++ y +20,7% relativo en BLEU en la macro de seis direcciones. Frente a Amrouche-2-1.3B, el autor declara más del doble de velocidad y menos de la mitad de huella (1,23 GB frente a 2,74 GB), sin publicar cifras de calidad comparativas en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un modelo afinado sobre un corpus comunitario, la cobertura dialectal y de registro depende de la composición del corpus AƔBALU.
- Riesgo de alucinación: en traducción automática se manifiesta como omisiones, repeticiones o traducciones inventadas; las direcciones hacia cabilio (eng→kab, fra→kab, arb→kab) tienen BLEU entre 6,51 y 8,56, lo que indica calidad limitada y necesidad de revisión humana.
- Limitaciones de contexto e idioma: solo cubre kab, en, fr y ar; no se declara longitud máxima de contexto. La dirección kab→arb es la de menor ganancia (+2,4% BLEU) y calidad cercana al modelo base.
- Restricciones de licencia: la licencia agbalu-community-model-1.0 permite uso personal, educativo, de investigación y comunitario no comercial; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial separado. Además, los pesos derivados de NLLB siguen sujetos a CC-BY-NC-4.0, por lo que un acuerdo con agbalu no autoriza por sí solo el uso comercial sin permiso del titular de derechos upstream.
- Caveats para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos en el dominio objetivo antes de desplegar. Los ejemplos de uso de la model card no conceden permisos comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Amrouche-2-600M
- Licencia del modelo: https://huggingface.co/agbalu/Amrouche-2-600M/resolve/main/LICENSE-MODEL
- Versión cuantizada int8: https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
- Modelo hermano de 1.3B: https://huggingface.co/agbalu/Amrouche-2-1.3B
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Contacto comercial: abderahmane.ainouche.ai@gmail.com
