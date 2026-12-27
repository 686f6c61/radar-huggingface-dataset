# karwin7664/AX-Gemma-4-12B-it-FITQ

## Resumen

AX-Gemma-4-12B-it-FITQ es una recopilación de pesos GGUF cuantizados con el esquema propietario FITQ (trellis) para ejecutar el modelo instructivo Gemma 4 12B IT de Google en GPUs NVIDIA con motor propio AmpereXceed-Dense (`axd`). Lo publica el usuario karwin7664 bajo licencia Gemma y su interés radica en que incluye un borrador de decodificación especulativa (DFlash, 5 capas, bloque 16) empaquetado en el propio repositorio, lo que permite acelerar la generación sin descargar un modelo auxiliar aparte.

El repositorio ofrece dos niveles de cuantización —FITQ_T4 (~4,13 bits por peso, SQNR de 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR de 26,92 dB)— más el borrador DFlash en FITQ_T4. Los artefactos han sido verificados de extremo a extremo en hardware físico con generación coherente en inglés y coreano y verificación sin pérdida de la decodificación especulativa, según el autor.

Su relevancia es acotada pero concreta: no es un modelo nuevo, sino un empaquetado especializado para el ecosistema CUDAXceed/AmpereXceed-Dense orientado a arquitecturas Ampere (`sm_80/86`) y compatibles Volta, Turing, Ada y Blackwell. Con 14,2 GB de repositorio y 11.907.350.320 parámetros según los metadatos del Hub, se posiciona como una alternativa para desplegar Gemma 4 12B con GGUF cuantizado en GPUs de consumo y centros de datos de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base google/gemma-4-12B-it); empaquetado GGUF cuantizado FITQ trellis |
| Parametros totales | 11.907.350.320 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el comando de ejemplo usa --ctx 32768) |
| Tipos de cuantizacion | FITQ_T4 (~4,13 bpw, SQNR 21,59 dB) y FITQ_T5 (~5,13 bpw, SQNR 26,92 dB); borrador DFlash en FITQ_T4 |
| Idiomas soportados | No disponibles (verificacion E2E mencionada en ingles y coreano) |
| Licencia | Gemma |
| Formato de pesos | GGUF (libreria amperexceed-dense) |
| Modelo base | google/gemma-4-12B-it |
| Borrador especulativo | z-lab/gemma4-12B-it-DFlash (5 capas, bloque 16) |
| Tamanio del repositorio | 14,2 GB |
| Descargas / likes | 2332 / 0 |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer denso de aproximadamente 11,9 mil millones de parámetros en su variante instructiva. Esta ficha no contiene datos sobre el número de tokens de entrenamiento, la composición del dataset ni procesos de ajuste (RLHF, DPO, etc.) empleados por Google para producir el modelo base; esos datos no se detallan en la información disponible.

La contribución del repositorio se sitúa en el plano de la cuantización y la aceleración de inferencia. FITQ es un cuantizador trellis (FITQ 1.0 / FITQ-128, según el repositorio fitq-Volta) que produce pesos GGUF con precisión mixta: la variante T4 ocupa 5,73 GiB y la T5 7,12 GiB. Además se empaqueta un borrador DFlash de 5 capas con bloque de 16 (358 MiB, ~597 MiB de VRAM total en conjunto con el borrador) que habilita decodificación especulativa. Según el autor, la verificación de esta decodificación especulativa es sin pérdida, y todos los artefactos incluyen sumas de verificación en `SHA256SUMS.txt`.

## Capacidades

- Generación de texto en modo instructivo (hereda las capacidades del modelo base Gemma 4 12B IT).
- Decodificación especulativa nativa mediante el borrador DFlash incluido (5 capas, bloque de 16), con verificación sin pérdida según el autor.
- Ejecución optimizada en GPUs NVIDIA con kernels para Ampere (`sm_80/86`), Volta (`sm_70`), Turing (`sm_75`), Ada (`sm_89`) y Blackwell (`sm_120a/121a`), a través de los motores CUDAXceed/AmpereXceed-Dense.
- Compatible con endpoints HTTP mediante el servidor `axd serve` (puerto configurable).
- Generación coherente verificada en inglés y coreano en pruebas E2E reales.
- Capacidades específicas de visión, tool calling, agentes o razonamiento extendido del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local de Gemma 4 12B en GPUs de consumo: con FITQ_T4 (5,73 GiB) cabe completo en VRAM en una RTX 3060 de 12 GB o una RTX 3090 de 24 GB, incluyendo el borrador DFlash en aproximadamente 597 MiB adicionales.
- Servicio HTTP de bajo consumo mediante `axd serve --model gemma4_12b_it_fitq_t4.gguf --drafter gemma4_12b_it_dflash_fitq_t4.gguf --ctx 32768 --port 8080`, adecuado para prototipos y entornos de desarrollo con un único proceso.
- Aceleración de generación de código en entornos de validación: el autor reporta 277,06 tok/s de throughput en V100 16 GB con FITQ_T4 + DFlash sobre el conjunto `sparkDash EN Code` a temperatura 0, con E[τ]=7,08 y verificación sin pérdida.
- Generación de prosa en coreano o inglés: 74,32 tok/s reportados en V100 16 GB con `sparkDash-KO Prose` a temperatura 0 (E[τ]=1,90), útil para tareas de redacción sin requisitos de baja latencia extrema.
- Integración en pipelines propios que requieran pesos GGUF con verificación de integridad mediante `SHA256SUMS.txt`, por ejemplo en flujos de despliegue reproducible en infraestructura Ampere como A100 o CMP 170HX.
- Evaluación de decodificación especulativa en investigación: el repositorio incluye tanto el cuantizado como el borrador, lo que permite medir el factor de aceleración y la aceptación del borrador (E[τ]) en distintas configuraciones de hardware sin ensamblar un pipeline externo.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los benchmarks propios del autor ejecutados en hardware físico (V100 16 GB, mejor de 3, con los conjuntos `sparkDash EN Code` y `sparkDash-KO`):

| Configuracion | Conjunto | Temperatura | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| V100 16GB · FITQ_T4 + DFlash | sparkDash EN Code | 0,0 | 277,06 | E[τ]=7,08, sin pérdida |
| V100 16GB · FITQ_T4 + DFlash | sparkDash-KO Prose | 0,0 | 74,32 | E[τ]=1,90, sin pérdida |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria estimada: FITQ_T4 requiere 5,73 GiB para los pesos más unos 358 MiB del borrador DFlash (aprox. 597 MiB de VRAM total adicionales según el autor, incluyendo buffers).
- FITQ_T5 ocupa 7,12 GiB; entra en GPUs de 12 GB o más con margen para contexto adicional.
- GPUs principales soportadas: arquitectura Ampere (`sm_80/86`), como A100, CMP 170HX, RTX 30.
- GPUs compatibles: Volta (V100, Titan V), Turing (T4, 2080 Ti, Quadro RTX 6000/8000), Ada (RTX 40, L40S, RTX 6000 Ada) y Blackwell (RTX PRO 6000, RTX 50, DGX Spark).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 3090 24 GB y previsiblemente en RTX 40/50 con 12 GB o más; el repositorio cita explícitamente RTX 3060 12 GB y RTX 3090 24 GB como ajuste recomendado para FIRQ_T4 y FITQ_T5.
- Despliegue: el autor suministra el servidor propio `axd` (AmpereXceed-Dense / CUDAXceed) con soporte de borrador especulativo. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: los únicos datos publicados son los de la tabla anterior (277,06 tok/s y 74,32 tok/s en V100 16 GB con FITQ_T4 + DFlash). No hay datos de latencia p50/p99 ni de otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad / notas |
|---|---|---|---|---|---|
| AX-Gemma-4-12B-it-FITQ | 11.907.350.320 (denso) | No disponible | GGUF FITQ (T4/T5) | Gemma | Hugging Face, 2332 descargas, motor CUDAXceed/axd |
| google/gemma-4-12B-it | No disponible | No disponible | Safetensors (formato nativo) | Gemma | Modelo base oficial en Hugging Face |
| z-lab/gemma4-12B-it-DFlash | No disponible | No disponible | No disponible | No disponible | Borrador de decodificación especulativa asociado al modelo base |

No se dispone en la información proporcionada de datos de rendimiento de terceros ni de comparativas con otros cuantizados (por ejemplo variantes GGUF estándar del mismo modelo base).

## Limitaciones y advertencias

- Es un empaquetado cuantizado del modelo base; la cuantización FITQ_T4 introduce una pérdida medible (SQNR 21,59 dB), aunque el autor afirme comportamiento sin pérdida en la verificación especulativa.
- El repositorio solo dispone de motores propios del ecosistema CUDAXceed/AmpereXceed-Dense; no se documenta compatibilidad con motores estándar como llama.cpp, vLLM, TGI u Ollama, lo que limita su portabilidad.
- La verificación reportada cubre inglés y coreano; la cobertura multilingüe completa de Gemma 4 12B IT no está confirmada en el repositorio.
- No se publican benchmarks estándar (MMLU, HumanEval, etc.) ni evaluación de sesgos o alucinaciones específica del modelo o de sus cuantizaciones.
- La licencia Gemma impone condiciones de uso (términos de uso de Gemma) que deben revisarse antes de uso comercial en producción.
- El modelo base es google/gemma-4-12B-it, propiedad de Google; este repositorio no es una distribución oficial y su soporte depende del autor del mismo.
- No se indica longitud de contexto máxima validada para esta cuantización; el valor 32768 aparece solo en el ejemplo de arranque de `axd serve`.

## Enlaces

- [karwin7664/AX-Gemma-4-12B-it-FITQ en Hugging Face](https://huggingface.co/karwin7664/AX-Gemma-4-12B-it-FITQ)
- [google/gemma-4-12B-it (modelo base)](https://huggingface.co/google/gemma-4-12B-it)
- [z-lab/gemma4-12B-it-DFlash (borrador especulativo)](https://huggingface.co/z-lab/gemma4-12B-it-DFlash)
- [CUDAXceed (repositorio principal)](https://github.com/wjsghk7664/CUDAXceed)
- [AmpereXceed-Dense](https://github.com/wjsghk7664/AmpereXceed-Dense)
- [Simulador y guía interactiva de CUDAXceed](https://wjsghk7664.github.io/CUDAXceed/)
- [Discussions y benchmarks de CUDAXceed](https://github.com/wjsghk7664/CUDAXceed/discussions)
- [fitq-Volta (cuantizador FITQ)](https://github.com/wjsghk7664/fitq-Volta)
- [Perfil del autor en X (@CudaXceed)](https://x.com/CudaXceed)
- [Patrocinio del proyecto](https://github.com/sponsors/wjsghk7664)
