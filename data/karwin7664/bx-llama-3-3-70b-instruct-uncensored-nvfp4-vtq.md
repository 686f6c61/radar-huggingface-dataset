# karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ

## Resumen

BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ es una conversión cuantizada en formato GGUF del modelo huihui-ai/Llama-3.3-70B-Instruct-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) de Llama-3.3-70B-Instruct de Meta. La publica el usuario karwin7664 y está pensada para ejecutarse con BlackwellXceed-Dense (bxd), un runtime propio orientado a GPUs Blackwell (sm_120a) con soporte nativo de NVFP4 y decodificación especulativa.

El repositorio incluye dos variantes de pesos: una NVFP4 nativa de 36,97 GiB para GPUs de 96 GB (RTX PRO 6000, B200) y una híbrida "Win32G" de 27,95 GiB que combina atención/cabeza en NVFP4 con FFN en VTQ_T3, diseñada para caber íntegramente en una RTX 5090 de 32 GB. Además, se acompaña de un drafter Llama-3.2-1B-Instruct en NVFP4 (671 MiB) para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo denso de 70B en una GPU de consumo de 32 GB mediante cuantización FP4 nativa y decodificación especulativa, algo que con cuantizaciones convencionales de 4 bits resulta ajustado o inviable. La licencia es la Llama 3.3 de Meta, con las restricciones que ello implica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3) |
| Parámetros totales | 70B (según el modelo base; recuento no verificado en este repo) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de `bxd serve`; el modelo base soporta más, pero no se especifica en la ficha) |
| Tipos de cuantización | NVFP4 (FP4 E2M1) nativa; híbrido NVFP4 + VTQ_T3 (Win32G) |
| Idiomas soportados | No disponibles en la ficha; el autor verifica generación en inglés y coreano |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (cuantizado, con runtime `blackwellxceed-dense`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.3-70B-Instruct, un transformer denso de 70.000 millones de parámetros desarrollado por Meta. Sobre esa base, huihui-ai aplicó una técnica de "abliteration" que elimina o atenúa las direcciones de activación asociadas al rechazo, dando lugar a la variante abliterated. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

La innovación de este repositorio es la cuantización: pesos NVFP4 nativos (formato FP4 E2M1 de Blackwell) y una variante híbrida Win32G que mantiene atención y cabeza en NVFP4 mientras cuantiza el FFN con VTQ_T3. Se acompaña de un drafter Llama-3.2-1B-Instruct en NVFP4 para decodificación especulativa, con una tasa de aceptación esperada E[τ] de 5,61 en código y 6,89 en estructurados, verificada según el autor en una V100 de 32 GB. El autor declara verificación end-to-end en hardware físico con checksums en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en inglés y coreano (verificado por el autor); otros idiomas no confirmados.
- Razonamiento y conversación multi-turno heredados de Llama-3.3-70B-Instruct.
- Generación de código y matemáticas (capacidades del modelo base).
- Modo "uncensored": ausencia de rechazos por contenido, gracias a la abliteration.
- Decodificación especulativa con drafter Llama-3.2-1B-Instruct en NVFP4.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se indica soporte de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Inferencia local de un 70B en una RTX 5090 de 32 GB: la variante Win32G (27,95 GiB) permite cargar el modelo completo en VRAM con el drafter incluido, algo inviable con cuantizaciones Q4_K_M estándar de 70B (~40 GiB).
- Generación de código en local sin censura: útil para entornos de desarrollo donde se necesita explorar código sensible (seguridad, exploits, scraping) sin filtros de rechazo, con decodificación especulativa para reducir latencia.
- Investigación sobre alineación y seguridad: la variante abliterated sirve como objeto de estudio para analizar cómo la eliminación de direcciones de rechazo afecta al comportamiento del modelo.
- Evaluación de cuantización FP4: comparar la calidad de NVFP4 nativa frente a VTQ_T3 híbrido en tareas de código y generación estructurada, usando los benchmarks `sparkDash` y `sparkDash-KO` del autor.
- Despliegue en servidores Blackwell (B200, RTX PRO 6000 96 GB): la variante NVFP4 nativa de 36,97 GiB ofrece máxima fidelidad de pesos en entornos de datacenter con sm_120a.
- Prototipado de pipelines con decodificación especulativa: el drafter de 1B permite medir ganancias de throughput (E[τ] ~5-7) en cargas de código y salidas estructuradas.
- Generación de contenido en coreano e inglés: el autor verifica coherencia en ambos idiomas, adecuado para aplicaciones bilingües.

## Benchmarks y rendimiento

| Configuración | Suite | Temp | Throughput | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (Win32G NVFP4-VTQ + Companion) | `sparkDash` EN / `sparkDash-KO` | 0.0 / 0.7 | No se reporta cifra de tok/s | E[τ]=5,61 (código) / 6,89 (estructurado), verificado en V100 32 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son las métricas de aceptación de decodificación especulativa del autor, sin cifras de throughput en tok/s.

## Requisitos de hardware

- VRAM para NVFP4 nativa: 36,97 GiB; requiere RTX PRO 6000 96 GB, B200 o configuración híbrida PCIe de 32 GB.
- VRAM para Win32G híbrida: 27,95 GiB; cabe íntegra en 1× RTX 5090 32 GB junto con el drafter de 671 MiB.
- GPU recomendadas: RTX 5090 (sm_120a), RTX PRO 6000, B200. El autor menciona verificación en V100 32 GB para la métrica E[τ].
- GPU de consumo: sí, en RTX 5090 32 GB con la variante Win32G; no en GPUs de 24 GB.
- Despliegue: runtime `bxd` (BlackwellXceed-Dense), comando `bxd serve --model ... --drafter ... --ctx 16384 --port 8080`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de tok/s; solo la tasa de aceptación especulativa E[τ].

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ | 70B denso | 16.384 (uso indicado) | NVFP4 / VTQ_T3 híbrido | llama3.3 | Hugging Face, runtime `bxd` |
| huihui-ai/Llama-3.3-70B-Instruct-abliterated | 70B denso | No disponible | BF16/FP16 original | llama3.3 | Hugging Face |
| Llama-3.3-70B-Instruct (Meta) | 70B denso | 128K (modelo base) | BF16/FP16 | llama3.3 | Hugging Face |
| Llama-3.2-1B-Instruct (drafter) | 1B denso | No disponible | NVFP4 | llama3.2 | Hugging Face (unsloth) |

La ventaja diferencial frente al modelo abliterated original es la cuantización FP4 nativa que reduce el tamaño de ~140 GB (BF16) a 27,95-36,97 GiB. Frente a Llama-3.3-70B-Instruct estándar, la diferencia es la ausencia de rechazos y el formato cuantizado para Blackwell. No hay datos de benchmarks comparativos para establecer diferencias de calidad.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sesgado sin filtros; no apta para producción orientada a usuarios finales sin moderación externa.
- Riesgo de alucinación inherente a un 70B; la cuantización FP4 puede degradar la calidad respecto al modelo en BF16, aunque el autor no reporta métricas de perplejidad.
- Contexto indicado de 16.384 tokens en el ejemplo de despliegue; el modelo base soporta 128K, pero no se confirma que la cuantización preserve el contexto completo.
- Idiomas confirmados solo inglés y coreano; no hay datos para español ni otros idiomas.
- Licencia llama3.3: restricciones de uso comercial de Meta (límite de 700 millones de usuarios mensuales, atribución, política de uso aceptable).
- Dependencia del runtime propietario `bxd` (blackwellxceed-dense); no hay confirmación de compatibilidad con llama.cpp, vLLM u Ollama.
- Hardware restringido a GPUs Blackwell (sm_120a) para NVFP4 nativo; el tag menciona verificación en V100, pero el runtime está orientado a Blackwell.
- El recuento de parámetros no está verificado en el repo; el tamaño de pesos no debe inferirse de él.
- Repositorio con 805 descargas y 0 likes; comunidad pequeña y poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/BX-Llama-3.3-70B-Instruct-Uncensored-NVFP4-VTQ
- Modelo base abliterated: https://huggingface.co/huihui-ai/Llama-3.3-70B-Instruct-abliterated
- Drafter: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Runtime BlackwellXceed-Dense: https://github.com/wjsghk7664/BlackwellXceed-Dense
