# GlassMasterTranslator/smart-glass-translator-models

## Resumen

`smart-glass-translator-models` es un repositorio de modelos de traducción automática neuronal recopilados por el proyecto GlassMasterTranslator para su aplicación Smart Glass Translator (Windows 11). No contiene modelos nuevos: empaqueta tres familias de modelos abiertos preexistentes (MADLAD-400 3B de Google, M2M-100 418M de Meta y 40 pares de OPUS-MT de la Universidad de Helsinki) convertidos a formato CTranslate2 y cuantizados a int8.

El propósito es ejecutar traducción automática completamente en local en un PC Windows, sin enviar texto a servicios en la nube. El repositorio ocupa 9,3 GB e incluye, para cada carpeta, la licencia original, el README de origen y un fichero `ORIGINE.txt` con la versión exacta, hashes SHA-256 de los ficheros originales y los cambios aplicados.

Es relevante como ejemplo de distribución empaquetada y optimizada para inferencia en CPU/GPU de consumo con CTranslate2, y como referencia de las licencias y atribuciones que deben respetarse al redistribuir modelos derivados (Apache 2.0, MIT y CC BY 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MADLAD-400, M2M-100 y OPUS-MT) |
| Parametros totales | MADLAD-400: 3B; M2M-100: 418M; OPUS-MT: no disponible por variante |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | 24 idiomas en MADLAD-3B (en, fr, de, es, it, bs, bg, hr, cs, da, nl, fi, el, hu, "no", pl, pt, ro, ru, sr, sk, sl, sv, tr); 40 pares OPUS-MT; M2M-100 multilingue (lista no disponible) |
| Licencia | Apache 2.0 (MADLAD-400), MIT (M2M-100), CC BY 4.0 (OPUS-MT); licencia compuesta `apache-2.0-mit-cc-by-4.0` |
| Formato de pesos | CTranslate2 (`model.bin`), int8 |

## Arquitectura y entrenamiento

Los tres componentes son transformers encoder-decoder de traducción automática neuronal: MADLAD-400 3B de Google (multilingüe, originalmente 400 idiomas), M2M-100 418M de Meta y los modelos OPUS-MT de Helsinki-NLP por pares de idiomas. No se ha entrenado ningún modelo nuevo en este repositorio; todo el entrenamiento corresponde a los autores originales, cuyos datos, composición de corpus y procedimientos de alineación no se detallan en la información disponible.

Los cambios aplicados por GlassMasterTranslator son exclusivamente de conversión y compresión: conversión a CTranslate2 y cuantización a int8 en todos los modelos. En MADLAD-3B, además, se eliminaron los word pieces de alfabetos no utilizados para reducir el tamaño, de modo que no es un reemplazo completo del modelo original de 400 idiomas: solo se conservan los 24 idiomas enumerados en la tabla de especificaciones. No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Traducción automática neuronal entre los 24 idiomas conservados en MADLAD-3B.
- Traducción directa entre pares de idiomas mediante los 40 modelos OPUS-MT incluidos (combinaciones entre inglés, francés, alemán, español e italiano, y entre inglés y búlgaro, checo, danés, neerlandés, finés, húngaro, polaco, ruso, eslovaco y sueco).
- Traducción multilingüe con M2M-100 418M.
- Inferencia local sin conexión a internet, orientada a la aplicación Smart Glass Translator para traducir texto en pantalla.
- Ejecución optimizada con CTranslate2 e int8, apta para CPU y GPU de consumo.
- Soporte de tool calling, agentes, visión, audio, razonamiento multi-paso o modo thinking: no disponible; el repositorio es exclusivamente de traducción.

## Casos de uso

- Traducción de texto en pantalla en tiempo real: integración en la app Smart Glass Translator para traducir subtítulos, menús o texto de aplicaciones Windows 11 sin salida a internet, usando CTranslate2 int8 para baja latencia en local.
- Traducción de documentación técnica multilingüe: MADLAD-3B cubre 24 idiomas europeos, útil para traducir README, manuales y textos de soporte entre inglés, español, francés, alemán, italiano y lenguas eslavas y nórdicas.
- Traducción por pares con alta especialización: los 40 modelos OPUS-MT permiten elegir el par exacto (por ejemplo, inglés-español) cuando se prioriza calidad en un par concreto frente a cobertura multilingüe.
- Procesamiento por lotes de corpus en local: convertir y traducir grandes volúmenes de texto en un PC o estación de trabajo sin coste por token ni dependencia de API externa.
- Herramientas de accesibilidad: traducción de contenido en pantalla para usuarios con barreras idiomáticas, ejecutándose en el propio equipo y preservando la privacidad del texto mostrado.
- Prototipado y evaluación de pipelines de traducción: comparar MADLAD-3B, M2M-100 y OPUS-MT sobre el mismo conjunto de pruebas en formato CTranslate2 antes de elegir el modelo para producción.
- Integración en aplicaciones de escritorio offline: distribuir los modelos junto con la app para entornos sin red (aulas, industria, equipos aislados), respetando las licencias y atribuciones de cada carpeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, para MADLAD-400, únicamente se probó realmente inglés ↔ francés en la aplicación.

## Requisitos de hardware

- MADLAD-400 3B en int8: aproximadamente 3-4 GB de peso en disco/RAM; inferencia viable en CPU moderna y en GPU de consumo con 6-8 GB de VRAM.
- M2M-100 418M en int8: menos de 1 GB; cabe en cualquier GPU de consumo e incluso en CPU.
- OPUS-MT (40 pares): modelos pequeños, del orden de decenas a cientos de MB cada uno en int8; aptos para CPU y GPUs básicas.
- Repo completo: 9,3 GB en disco.
- Despliegue: CTranslate2 (librería nativa del repositorio); no se indica compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier RTX con 6-8 GB o superior es suficiente para MADLAD-3B int8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este repo (MADLAD-3B int8) | 3B | no disponible | Apache 2.0 | CTranslate2 int8 | 24 idiomas tras poda de alfabetos |
| google/madlad400-3b-mt (original) | 3B | no disponible | Apache 2.0 | safetensors | 400 idiomas, mayor tamaño |
| facebook/m2m100_418M (original) | 418M | no disponible | MIT | PyTorch | Multilingüe, sin cuantizar |
| OPUS-MT (Helsinki-NLP) | no disponible | no disponible | CC BY 4.0 | PyTorch / CTranslate2 | Modelos por par de idiomas |

## Limitaciones y advertencias

- No son modelos nuevos ni avalados por los autores originales (Google, Meta, Helsinki-NLP); son conversiones de terceros.
- MADLAD-3B está podado: no sustituye al modelo original de 400 idiomas y solo conserva 24 idiomas.
- Solo se probó realmente inglés ↔ francés en MADLAD-400 según la model card; el resto de pares no está validado por el autor del empaquetado.
- La traducción automática comete errores; no debe usarse para decisiones médicas, legales o de seguridad.
- Licencias distintas por carpeta (Apache 2.0, MIT, CC BY 4.0): el uso comercial exige cumplir la atribución de CC BY 4.0 y las condiciones de cada licencia original.
- No hay ficheros pickle; `model.bin` es formato binario CTranslate2, por lo que no es directamente cargable con transformers.
- No se documentan sesgos, cobertura real de idiomas por variante OPUS-MT ni métricas de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GlassMasterTranslator/smart-glass-translator-models
- Modelo base MADLAD-400 3B: https://huggingface.co/google/madlad400-3b-mt
- Modelo base M2M-100 418M: https://huggingface.co/facebook/m2m100_418M
- OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/OPUS-MT-train
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Licencia compuesta: LICENSE.md dentro del repositorio
