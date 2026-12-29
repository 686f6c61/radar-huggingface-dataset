# cstr/CrispArabic-GGUF

## Resumen
CrispArabic-GGUF es un conjunto de pesos en formato GGUF de los modelos experimentales ar_v2 de CrispEmbed, orientados a etiquetado superficial del arabe (POS, dependencias y etiquetado de entidades) mediante un decoder nativo de token-classification. Lo publica el usuario cstr en Hugging Face con licencia MIT y esta pensado para ejecutarse con compilaciones de CrispEmbed que soporten crisp_ar_v2 y el modulo arabe activado. No es un modelo generativo ni un LLM conversacional: es un componente compacto de analisis linguistico que recibe frases pre-tokenizadas y produce decisiones de etiquetado.

Los tres anchos disponibles (sm, md y lg) se entrenaron sobre 1.436.233 tokens superficiales, con 272.184 tokens de desarrollo y 256.256 en los splits de retencion antes de la evaluacion separada sobre PADT. El repo ocupa aproximadamente 0,1 GB y se distribuye en variantes f32, f16, q8_0 y q4_0. La variante recomendada en la model card para empezar es ar_v2_md-q8_0.gguf.

La relevancia del proyecto esta en su transparencia metodologica: la model card publica las fuentes de datos, los recuentos de tokens, los lobbies de evaluacion y las metricas de fidelidad de conversion, y documenta explicitamente que parte de la supervision sintactica proviene de anotaciones automaticas. No obstante, los resultados de retencion son modestos en dependencias y el propio autor advierte de errores sustanciales y de que las puntuaciones sobre hadiz y libros historicos no deben usarse como evidencia de fiabilidad academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (decoder de token-classification de CrispEmbed, con modulos de POS, relaciones, entidades y arcos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32, f16, q8_0, q4_0 (variantes sm, md y lg) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
Los modelos ar_v2 son decoders nativos de CrispEmbed entrenados para etiquetado superficial, etiquetado de entidades y puntuacion de dependencias sobre arabe. Se publican tres anchos (sm, md y lg) y cuatro precisiones (f32, f16, q8_0 y q4_0). El modelo recibe frases ya pre-tokenizadas; las decisiones decodificadas se distribuyen en cuatro cabeceras: POS, relaciones, entidades y arcos.

El entrenamiento se realizo sobre 1.436.233 tokens superficiales, con 272.184 tokens de desarrollo y 256.256 en los splits de retencion antes de la evaluacion sobre PADT. Las fuentes incluyen hadiz (abudawud, bukhari, ibnmajah, malik, muslim, nasai, tirmidhi), iahlt, quran, tatoeba, logica, filosofia y teologia. Los recuentos, desglosados en la model card, van desde 4.667 tokens de filosofia hasta 768.373 de iahlt. La model card indica que la mayor parte de la supervision sintactica procede de anotaciones automaticas, y que los resultados sobre hadiz y libros miden acuerdo con el profesor, sin sintaxis de referencia independiente para esos dominios. No se menciona RLHF ni DPO.

En cuanto a la conversion, los sesgos permanecen en f32 y solo algunas matrices reciben overrides explicitos a f16. La fidelidad de conversion se midio sobre un panel de 36 frases, con coseno minimo entre 0,974921 (ar_v2_sm-q4_0) y 1,000000 (f32 y f16). Los tokens exactos fueron 171/171 en q8_0 y 171/171 en sm-f16, mientras que en q4_0 descendieron a 165/171 (md) y 167/171 (sm).

## Capacidades
- Etiquetado de POS superficial en arabe, orientado a categorias de tallo soportadas (MASAQ) y a POS superficial (PADT).
- Etiquetado de entidades con las clases PER, LOC y ORG (evaluado sobre IAHLT con micro-F1).
- Puntuacion de dependencias: UAS y LAS aproximados mediante el decoder nativo.
- Analisis por frase pre-tokenizada; no es un modelo generativo y no admite prompts en lenguaje natural.
- Soporte multilingue limitado al arabe; no hay indicios de otras lenguas en la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso
- Preprocesado linguistico en pipelines de NLP arabe: el modelo sirve para obtener etiquetas POS y de entidades en corpus de noticias o texto general antes de alimentar un buscador o un indexador. Su tamano (del orden de 1 a 13 MB segun variante) permite ejecutarlo en CPU.
- Etiquetado de entidades en documentos administrativos: util para extraer personas, lugares y organizaciones de textos acotados, siempre que se revise la salida por la tasa de error documentada.
- Analisis exploratorio de corpus arabes: permite obtener una senal rapida de POS y dependencias para agrupar o filtrar documentos antes de anotaciones humanas costosas.
- Investigacion sobre cuantizacion fiel en GGUF: el repo publica coseno minimo y tokens exactos por variante, lo que permite estudiar el impacto de q8_0 y q4_0 en tareas de token-classification.
- Evaluacion comparativa de modelos de analisis arabe: los resultados por variante (MASAQ, IAHLT, PADT) sirven como linea base para investigacion reproducible con datos publicos.
- Integracion en entornos con CrispEmbed: el comando de la model card (`CRISPEMBED_ARABIC_NLP=1 crisp-ar --model ...`) muestra el flujo de ejecucion para experimentos locales, con la advertencia de que la rama de implementacion puede no estar en releases publicos.

## Benchmarks y rendimiento
Resultados de retencion (%) de la model card, sobre 680 frases de test y con proyecciones ambiguas enmascaradas:

| GGUF | MASAQ POS | IAHLT F1 | PADT POS | PADT UAS | PADT LAS |
|---|---:|---:|---:|---:|---:|
| ar_core_sm-f32 | 31,65 | 8,30 | 37,18 | 6,81 | 3,07 |
| ar_core_md-f32 | 31,79 | 8,37 | 36,12 | 7,66 | 3,51 |
| ar_core_lg-f32 | 33,48 | 8,13 | 36,67 | 7,63 | 3,85 |
| ar_v2_sm-f32 | 68,16 | 79,54 | 62,47 | 40,04 | 26,27 |
| ar_v2_sm-q8_0 | 68,16 | 79,53 | 62,51 | 39,90 | 26,17 |
| ar_v2_sm-q4_0 | 68,38 | 79,32 | 61,64 | 39,81 | 25,91 |
| ar_v2_md-f32 | 71,24 | 80,38 | 67,43 | 39,42 | 27,70 |
| ar_v2_md-q8_0 | 71,21 | 80,34 | 67,47 | 39,46 | 27,70 |
| ar_v2_md-q4_0 | 70,66 | 80,27 | 67,06 | 39,02 | 27,43 |
| ar_v2_lg-f32 | 65,03 | 80,59 | 64,09 | 37,59 | 25,33 |
| ar_v2_lg-q8_0 | 65,15 | 80,61 | 64,12 | 37,57 | 25,32 |
| ar_v2_lg-q4_0 | 64,62 | 80,54 | 63,66 | 36,78 | 24,83 |

Fidelidad de conversion sobre un panel separado de 36 frases (coseno minimo entre POS, relaciones, entidades y arcos; tokens exactos):

| GGUF | Bytes | Coseno minimo | Tokens exactos | Overrides F16 |
|---|---:|---:|---:|---|
| ar_v2_sm-f32 | 4.215.744 | 1,000000 | 171/171 | none |
| ar_v2_sm-f16 | 2.108.416 | 1,000000 | 171/171 | none |
| ar_v2_sm-q8_0 | 1.120.576 | 0,999796 | 171/171 | none |
| ar_v2_sm-q4_0 | 599.616 | 0,974921 | 167/171 | mixer, arc |
| ar_v2_md-f32 | 12.743.872 | 1,000000 | 171/171 | none |
| ar_v2_md-f16 | 6.372.608 | 1,000000 | 171/171 | none |
| ar_v2_md-q8_0 | 3.394.688 | 0,999824 | 171/171 | arc |
| ar_v2_md-q4_0 | 1.837.376 | 0,991883 | 165/171 | mixer, labels |
| ar_v2_lg-f32 | 25.781.824 | 1,000000 | 171/171 | none |
| ar_v2_lg-f16 | 12.891.776 | 1,000000 | 171/171 | none |
| ar_v2_lg-q8_0 | 6.849.536 | 0,999910 | 171/171 | none |
| ar_v2_lg-q4_0 | 3.635.840 | 0,984755 | 169/171 | labels |

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial; por tamano de fichero, las variantes q8_0 y q4_0 ocupan entre aproximadamente 1,1 MB (sm) y 6,8 MB (lg) en disco, por lo que la huella de memoria es minima y cabe en CPU.
- GPU recomendadas: no hay recomendaciones del autor; cualquier GPU consumer es sobrada, y no se requiere GPU.
- Cabe en consumer GPU: si, en todas (incluidas integradas).
- Opciones de despliegue: el autor indica usar CrispEmbed con soporte de crisp_ar_v2 y CRISPEMBED_ARABIC_NLP=1; el soporte en vLLM, llama.cpp u Ollama no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado alternativas externas en la informacion disponible. La comparativa interna entre los tres anchos ar_v2 se muestra en la tabla de benchmarks: el ancho md obtiene el mejor MASAQ POS (71,21-71,24), el lg el mejor IAHLT F1 (80,54-80,61) y el md el mejor PADT POS (67,06-67,47) y LAS (27,43-27,70); el ancho sm es el mas compacto (599.616 bytes en q4_0).

## Limitaciones y advertencias
- El propio autor advierte de que los modelos compactos cometen errores sustanciales; gran parte de la supervision sintactica proviene de anotaciones automaticas.
- Los resultados sobre hadiz y libros historicos miden acuerdo con el profesor y carecen de sintaxis de referencia independiente; no deben usarse como evidencia de fiabilidad academica.
- El modelo no ofrece una lectura verificada de textos sagrados.
- Ejemplo documentado de fallo: en la frase de prueba, la variante md-q8_0 detecta persona y lugar pero asigna X a "Ahmad" y NOUN a "El Cairo"; la precision en dependencias sigue siendo limitada incluso en noticias.
- El idioma soportado es solo arabe; no se documentan otras lenguas.
- La implementacion (rama local de CrispEmbed) puede no estar presente en releases publicos, lo que condiciona la reproducibilidad.
- La licencia de los pesos es MIT, pero el material fuente conserva sus propios terminos (MASAQ CC BY 4.0, Tanzil CC BY 3.0, Tatoeba CC BY 2.0 FR, ediciones de dominio publico). No se distribuyen textos fuente ni tensores de terceros en los GGUF.
- La model card no documenta sesgos especificos, riesgo de alucinacion (no es generativo) ni longitudes de contexto.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/cstr/CrispArabic-GGUF
- MASAQ v3: https://doi.org/10.17632/9yvrzxktmr.3
- Tanzil: https://tanzil.net/ ; licencia de texto: https://tanzil.net/docs/Text_License
- Hadith for LaTeX: https://ctan.org/pkg/hadith
- Mi'yar al-ilm (Bibliotheca Alexandrina, Internet Archive): https://archive.org/details/AAlexandrina-141230
- Tawali' al-anwar: https://archive.org/details/AAlexandrina-188001
- Risalat al-tawhid: https://archive.org/details/AAlexandrina-193574
- Tatoeba (descargas): https://tatoeba.org/en/downloads
