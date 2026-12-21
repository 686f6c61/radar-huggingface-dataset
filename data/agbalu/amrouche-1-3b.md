# agbalu/Amrouche-1.3B

## Resumen

Amrouche-1.3B es un modelo de traduccion automatica neuronal especializado en kabyle (taqbaylit, codigo `kab_Latn`), una lengua bereber de bajos recursos. Lo desarrolla el usuario agbalu y se obtiene mediante ajuste fino de `facebook/nllb-200-distilled-1.3B` sobre 544.729 pares de frases paralelas escritas por humanos procedentes del corpus paralelo AƔBALU, excluyendo los datos web-mined de NLLB. El modelo cubre las cuatro direcciones entre kabyle, ingles y frances (kab-en, en-kab, kab-fr, fr-kab).

La relevancia del modelo radica en que supera al NLLB-200 base en las cuatro direcciones, con las mayores ganancias al generar kabyle: +4,81 chrF++ y +40,3 % de BLEU relativo en ingles a kabyle, y +4,22 chrF++ y +32,5 % en frances a kabyle. Ademas, elimina la deriva ortografica del modelo base gracias a un normalizador propio y a un vocabulario recortado a los 52.209 tokens activos en el dominio de entrenamiento, lo que reduce el tamano del modelo y el consumo de memoria.

El modelo tiene 1.161.745.408 parametros, se distribuye en formato safetensors (tamano del repositorio: 4,7 GB) y su licencia es la AƔBALU Community Model License 1.0, de uso gratuito solo para fines no comerciales. Existe una generacion posterior, la serie Amrouche-2, que lo sustituye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100, clase `M2M100ForConditionalGeneration`) |
| Parametros totales | 1.161.745.408 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el repo ocupa 4,7 GB) |
| Idiomas soportados | kab (kabyle, `kab_Latn`), en (ingles), fr (frances) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso comercial requiere acuerdo aparte) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Amrouche-1.3B es un modelo de traduccion encoder-decoder basado en la arquitectura M2M100 de NLLB-200. Parte de `facebook/nllb-200-distilled-1.3B` y se ajusta sobre 544.729 pares de frases paralelas humanas del corpus AƔBALU, sin incluir los datos web-mined de NLLB. Una innovacion tecnica destacable es el recorte de la matriz de embeddings: de los 256.206 tokens del vocabulario original de NLLB se conservan los 52.209 tokens activos en el dominio de entrenamiento, lo que reduce el tamano del modelo y la sobrecarga de memoria. Como consecuencia, los IDs de token deben reasignarse mediante el fichero `keep.json` incluido en el repositorio.

El modelo se evalua sobre FLORES+ devtest con sacreBLEU y chrF++ frente a la referencia `kab_Latn` corregida ortograficamente. El autor destaca que el modelo genera de forma nativa los caracteres canonicos del kabyle en alfabeto latino (`ɣ ɛ ḥ ḍ ṣ ṭ ẓ ṛ č ǧ ţ`) sin deriva fonetica ni de caracteres: al pasar hipotesis y referencia por el normalizador versionado de AƔBALU, la brecha ortografica es de 0,00 chrF++ en en-kab y fr-kab, frente a +0,17 y +0,19 en el NLLB-1.3B base. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica bidireccional entre kabyle e ingles, y entre kabyle y frances (cuatro direcciones).
- Generacion de texto en kabyle con ortografia canonica en alfabeto latino, sin sustituciones por caracteres homoglifos.
- Traduccion por pivotaje: para idiomas distintos de ingles y frances, se traduce primero a ingles con NLLB-200 estandar y despues a kabyle con Amrouche-1.3B.
- Integracion estandar con `transformers` y `torch` mediante `M2M100ForConditionalGeneration`, sin necesidad de `trust_remote_code`.
- Compatibilidad con el pipeline `translation` de Hugging Face (etiqueta del Hub).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica al kabyle: el modelo puede traducir manuales, guias y documentacion de software del ingles o el frances al kabyle, con mejor fidelidad sintactica y morfologica que NLLB-200 base (+40,3 % de BLEU relativo en en-kab).
- Localizacion de interfaces y contenidos digitales: para aplicaciones y sitios web dirigidos a hablantes de taqbaylit, el modelo permite generar cadenas de interfaz y textos de ayuda desde frances o ingles manteniendo la ortografia canonica.
- Subtitulado y traduccion de contenidos audiovisuales: transcripciones y subtitulos en frances o ingles pueden verterse a kabyle para medios comunitarios y educativos.
- Preservacion y difusion cultural: traduccion de materiales educativos, textos literarios y contenidos de patrimonio cultural al kabyle, ambito donde los modelos genericos rinden peor por la escasez de datos.
- Traduccion inversa kabyle a ingles o frances: para investigadores y periodistas que necesitan comprender textos en kabyle, el modelo ofrece +9,7 % y +13,6 % de BLEU relativo frente al base en kab-en y kab-fr respectivamente.
- Pivotaje multilingue: para traducir de un idioma sin par directo con el kabyle (por ejemplo, aleman o espanol), se encadena NLLB-200 estandar hacia ingles y Amrouche-1.3B de ingles a kabyle, tal como recomienda el autor.
- Investigacion en lenguas de bajos recursos: como linea base reproducible para experimentos de traduccion automatica en bereber, con evaluacion documentada en FLORES+ devtest y normalizacion ortografica versionada.

## Benchmarks y rendimiento

Resultados declarados por el autor en FLORES+ devtest (referencia `kab_Latn` corregida ortograficamente), comparando el NLLB-200 base con Amrouche-1.3B:

| Direccion | chrF++ (Base → Amrouche-1.3B) | BLEU (Base → Amrouche-1.3B) | Ganancia relativa de BLEU |
|---|---|---|---|
| eng → kab | 31,53 → 36,34 (+4,81) | 7,74 → 10,86 | +40,3 % |
| fra → kab | 30,21 → 34,43 (+4,22) | 6,33 → 8,39 | +32,5 % |
| kab → eng | 44,60 → 46,25 (+1,65) | 23,06 → 25,29 | +9,7 % |
| kab → fra | 42,00 → 45,10 (+3,10) | 19,46 → 22,10 | +13,6 % |

Notas del autor: el BLEU de 10,86 en eng → kab se compara con la linea base publicada de NLLB de 6,2 BLEU para kabyle, reproducida en 6,02 BLEU con `nllb-200-distilled-600M` bajo el mismo arnes de evaluacion. Las ganancias se concentran en la generacion de kabyle (lado objetivo), donde el modelo base tiene debilidades de sintaxis y morfologia.

Consistencia ortografica (brecha ortografica en chrF++ al normalizar hipotesis y referencia):

| Condicion de evaluacion | NLLB-1.3B base | Amrouche-1.3B |
|---|---|---|
| eng → kab | +0,17 | 0,00 |
| fra → kab | +0,19 | 0,00 |

Los resultados del model-index figuran como no verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,16 mil millones de parametros, los pesos en BF16 ocupan aproximadamente 2,3 GB; el repositorio completo ocupa 4,7 GB. En FP32 se requeririan unos 4,6 GB solo para pesos.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es apto para GPU de consumo con al menos 6-8 GB de VRAM en BF16/FP16, aunque el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: si, segun el tamano de parametros, aunque no hay datos oficiales de latencia ni de memoria pico.
- Opciones de despliegue: `transformers` con `torch` (clase `M2M100ForConditionalGeneration`, sin `trust_remote_code`); requiere reasignacion de IDs de token con `keep.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. La serie Amrouche-2 dispone de versiones CTranslate2 int8 para CPU, pero no se indica que existan para Amrouche-1.3B.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FLORES+ devtest) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amrouche-1.3B | 1,16B | no disponible | eng→kab 36,34 chrF++ / 10,86 BLEU | agbalu-community-model-1.0 (no comercial) | Hugging Face |
| facebook/nllb-200-distilled-1.3B (base) | 1,3B | no disponible | eng→kab 31,53 chrF++ / 7,74 BLEU | CC-BY-NC-4.0 | Hugging Face |
| nllb-200-distilled-600M | 600M | no disponible | eng→kab 6,02 BLEU (mismo arnes) | CC-BY-NC-4.0 | Hugging Face |
| Amrouche-2-1.3B (sucesor) | 1,37B | no disponible | 38,22 macro chrF++ en FLORES+ devtest | no disponible en la informacion proporcionada | Hugging Face |

La serie Amrouche-2 (1.3B y 600M, mas versiones CTranslate2 int8) sustituye a Amrouche-1.3B con vocabulario completo de 256.206 tokens, soporte de arabe estandar moderno (`arb_Arab`) e integracion nativa con el pipeline de Hugging Face.

## Limitaciones y advertencias

- Restricciones de licencia: la AƔBALU Community Model License 1.0 solo permite uso personal no comercial, educacion, investigacion y uso comunitario. El uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago aparte.
- Restriccion upstream: los pesos derivados de NLLB siguen sujetos a CC-BY-NC-4.0; un acuerdo comercial con AƔBALU no autoriza por si solo el uso comercial de esos pesos, y se necesita tambien permiso del titular de derechos upstream.
- Alcance limitado: solo cubre las cuatro direcciones entre kabyle, ingles y frances. La traduccion directa de kabyle a otros idiomas esta fuera de alcance; se recomienda pivotar por `kab → eng`.
- Riesgo de alucinacion: como todo modelo de traduccion neuronal, puede producir traducciones fluidas pero incorrectas, especialmente en textos especializados o fuera de dominio; no esta certificado para traducciones de seguridad critica, clinicas o legalmente vinculantes sin revision humana cualificada.
- Complejidad de integracion: el recorte del vocabulario obliga a reasignar IDs de token con `keep.json`; omitir este paso produce salidas incorrectas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Estado del proyecto: el autor marca el modelo como superado por la serie Amrouche-2, que corrige el remapeo de tokens y las sustituciones `<unk>`; para nuevos despliegues se recomienda evaluar la generacion 2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Amrouche-1.3B
- Licencia del modelo: https://huggingface.co/agbalu/Amrouche-1.3B/blob/main/LICENSE-MODEL
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-1.3B
- Sucesor Amrouche-2-1.3B: https://huggingface.co/agbalu/Amrouche-2-1.3B
- Sucesor Amrouche-2-600M: https://huggingface.co/agbalu/Amrouche-2-600M
- Version CTranslate2 int8 de Amrouche-2-1.3B: https://huggingface.co/agbalu/Amrouche-2-1.3B-CT2-int8
- Version CTranslate2 int8 de Amrouche-2-600M: https://huggingface.co/agbalu/Amrouche-2-600M-CT2-int8
- Contacto comercial: mailto:abderahmane.ainouche.ai@gmail.com
