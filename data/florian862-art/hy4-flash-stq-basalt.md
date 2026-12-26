# florian862-art/Hy4-flash-STQ-Basalt

## Resumen

Hy4-flash-STQ-Basalt es un paquete de cuantización experimental del modelo multimodal `tencent/Hy4-flash`, publicado por el usuario `florian862-art`. Se trata de una conversión de los 41 expertos enrutados del modelo base (arquitectura MoE con pipeline `image-text-to-text`) a un formato propio denominado STQ `PAIR1` (v8) a 4.000 bits por peso, manteniendo el tronco denso en Q8_0/BF16, el codificador de visión SigLIP2 y un borrador especulativo DFly2.

El paquete está diseñado específicamente para el motor de inferencia Basalt (no para vLLM, llama.cpp ni Ollama) y su rasgo diferencial es la gestión de memoria: incluye un flujo Engram de 59,01 GiB en `F8_E4M3_RAW` que se lee directamente desde NVMe, de modo que el modelo activo ocupa 79,58 GiB en RAM/VRAM en lugar de los 138,59 GiB del archivo completo. Según el autor, este enfoque reduce la divergencia KL respecto a BF16 un 24,2 % frente a la cuantización oficial NVFP4.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de gran tamaño en estaciones NVIDIA de 16–32 GB de VRAM con 96–128 GB de RAM, y porque ilustra una alternativa comunitaria a los formatos de cuantización estándar. La contrapartida es que depende de un PR aún no fusionado en Basalt (PR #2593), por lo que no funciona en versiones estables del motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer multimodal; 41 expertos enrutados cuantizados a STQ `PAIR1` v8, tronco denso en Q8_0/BF16, codificador de visión SigLIP2 y borrador especulativo DFly2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ `PAIR1` (v8) a 4.000 bpw en expertos; Q8_0/BF16 en tronco denso; `F8_E4M3_RAW` en Engram; referencia a NVFP4 y a híbridos Q5_K/Q4_K del ecosistema Basalt |
| Idiomas soportados | inglés (en), chino (zh), alemán (de) y multilingüe |
| Licencia | Tencent Hy License v1.0 (`other`, `tencent-hy-license`) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); el repositorio ocupa 297,6 GB |
| Tamaño activo en RAM+VRAM | 79,58 GiB (69,55 GiB expertos + 10,03 GiB tronco/visión/DFly2) |
| Tamaño del archivo `.basalt` | 138,59 GiB, incluyendo 59,01 GiB de Engram leídos desde NVMe |
| Librería / motor | `basalt` (jesdga95/basalt, soporte en PR #2593 pendiente de fusión) |
| Modelo base | tencent/Hy4-flash |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal que combina un tronco denso con 41 expertos enrutados y un codificador de visión SigLIP2. Esta ficha corresponde a una cuantización comunitaria, no a un entrenamiento nuevo: el autor indica que los expertos se cuantizaron directamente desde los pesos BF16 oficiales de `tencent/Hy4-flash` mediante un pipeline calibrado con Hessian multidominio y compensación de error de activación de extremo a extremo, con un convertidor acelerado por GPU en su versión v2.

Sobre esa base, el paquete añade dos componentes técnicos propios: un borrador de decodificación especulativa `DFly2` y un Engram de 59,01 GiB en formato `F8_E4M3_RAW` calificado como sin pérdida, que se transmite por streaming desde NVMe con la opción `--ple-io direct` del motor Basalt. El autor también menciona kernels AVX2 de decodificación amplia, enrutado por niveles de VRAM y soporte multi-GPU con `--gpu-mode peer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con codificador de visión SigLIP2.
- Comprensión de imágenes y texto combinados en una misma conversación.
- Capacidad multilingüe en inglés, chino y alemán, con etiqueta genérica `multilingual`.
- Decodificación especulativa mediante el borrador DFly2, orientada a acelerar la generación.
- Ejecución en modo híbrido VRAM + RAM + NVMe, con streaming del Engram sin ocupar memoria principal.
- Soporte de tool calling, function calling y modo agente: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Parámetros totales y activos: no disponibles, por lo que no se puede detallar la ratio de activación de los expertos.

## Casos de uso

- Inferencia multimodal en estaciones de trabajo modestas: con 16 GB de VRAM y 96–128 GB de RAM se puede servir un MoE multimodal de 138,59 GiB en disco, porque solo 79,58 GiB quedan activos y el Engram se lee desde NVMe.
- Procesamiento de documentos con imágenes en servidores internos: el pipeline `image-text-to-text` permite extraer y describir información de capturas, gráficos o páginas escaneadas sin enviar datos a la nube.
- Atención multilingüe en inglés, chino y alemán: útil para equipos con documentación y soporte en esos tres idiomas, aunque la cobertura fuera de ellos no está garantizada.
- Experimentación en cuantización de MoE: el paquete sirve como referencia reproducible del enfoque STQ `PAIR1` a 4.000 bpw, con métricas KLD y Top-1 frente a BF16 y NVFP4.
- Evaluación comparativa de formatos: permite medir en un mismo motor la diferencia entre cuantización propia y NVFP4 oficial, útil para decidir qué formato desplegar en producción.
- Aplicaciones de bajo presupuesto de memoria con caché en disco: cargas de trabajo donde la latencia de acceso a NVMe es aceptable a cambio de reducir la VRAM necesaria.
- Prototipado de decodificación especulativa: el borrador DFly2 permite estudiar aceleraciones de generación en modelos MoE grandes sin infraestructura de centro de datos.

## Benchmarks y rendimiento

| Métrica | STQ v2 (4.000 bpw) | STQ v1 (FullLDLQ) | NVFP4 oficial | Híbrido Q5_K/Q4_K |
|---|---|---|---|---|
| KLD frente a BF16 (mediana) | 0,1601 | 0,1741 | 0,2090 | 0,1444 |
| KLD frente a BF16 (p99) | 0,0220 / 2,559 | 0,0241 / 2,870 | no disponible | no disponible |
| Top-1 frente a BF16 | 87,82 % | 87,05 % | 86,14 % | 88,86 % |
| KLD multidominio | 0,0135 | 0,0155 | no disponible | no disponible |
| Multi-domain Top-1 | 97,05 % | 96,85 % | no disponible | no disponible |
| Prefill pp8k / pp16k | 1.441 / 1.801 t/s | 1.266 / no disponible | no disponible | no disponible |
| Decode conv / struct / prose (DFly2) | 52,0 / 95,9 / 51,9 t/s | 58,4 / 102,5 / 61,9 t/s | no disponible | no disponible |

Según el autor, frente a NVFP4 oficial la KLD es un 24,2 % menor (0,16082 frente a 0,21209, Δ = −0,05127 ± 0,00605 con IC del 95 % [−0,06284, −0,03928]) y gana 1,56 ± 0,25 puntos porcentuales de Top-1, con paridad total en VRAM. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- Memoria activa: 79,6 GiB de RAM+VRAM (69,55 GiB de expertos y 10,03 GiB de tronco, visión y DFly2).
- Memoria en disco: 138,59 GiB para el archivo `.basalt`, de los cuales 59,01 GiB son el Engram leído desde NVMe; se requiere almacenamiento NVMe rápido.
- Configuración recomendada: 96–128 GB de RAM del sistema junto con una GPU de 16 GB o de 32 GB o más, o bien dos GPU de 16 GB con `--gpu-mode split` o `--gpu-mode peer`.
- Despliegue: exclusivamente mediante el motor Basalt compilado desde el PR #2593 mientras siga pendiente de fusión. Para el Basalt upstream están indicados los paquetes alternativos híbridos Q4_K/Q3_K y Q6_K/NVFP4 del mismo autor.
- Rendimiento medido por el autor: prefill de 1.441 t/s (pp8k) y 1.801 t/s (pp16k); decodificación de 52,0 t/s en conversación, 95,9 t/s en estructurado y 51,9 t/s en prosa.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible; el formato `.basalt` no es interoperable con esos motores según la documentación del paquete.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria activa | Licencia | Motor |
|---|---|---|---|---|---|
| Hy4-flash STQ v2 (esta ficha) | no disponible | no disponible | 79,6 GiB RAM+VRAM | Tencent Hy License v1.0 | Basalt (PR #2593) |
| Hy4-flash NVFP4 oficial | no disponible | no disponible | 87,8 GiB | Tencent Hy License v1.0 | no disponible |
| Hy4-flash híbrido Q5_K/Q4_K | no disponible | no disponible | 100,7 GiB | Tencent Hy License v1.0 | Basalt upstream |
| Hy4.1-flash STQ (línea 4.000/3.500/3.000 bpw) | no disponible | no disponible | no disponible | no disponible | Basalt (DFly2.1) |

Las cuatro variantes comparten el modelo base de Tencent y la misma licencia; la diferencia relevante es la memoria activa y el soporte del motor: la STQ v2 reduce la huella frente a NVFP4 y al híbrido Q5_K/Q4_K, pero exige una compilación no fusionada de Basalt. El híbrido Q5_K/Q4_K obtiene mejor KLD (0,1444) y Top-1 (88,86 %) que la STQ v2, a cambio de 21 GiB más de memoria activa.

## Limitaciones y advertencias

- Soporte incompleto: el paquete depende del PR #2593 de `jesdga95/basalt`, pendiente de fusión; en el Basalt upstream actual no se puede ejecutar este archivo.
- Formato propietario `.basalt`: no hay rutas de despliegue indicadas para vLLM, llama.cpp, Ollama ni TGI.
- Naturaleza experimental: está etiquetado como `experimental` y con la versión `v2`; el autor mantiene una versión `v1` archivada y una línea posterior Hy4.1-flash, lo que indica evolución rápida y posible falta de estabilidad de API.
- Licencia Tencent Hy License v1.0: no es una licencia open source estándar; deben revisarse las restricciones comerciales antes de cualquier uso en producción.
- Idiomas: solo se declaran inglés, chino, alemán y una etiqueta genérica multilingüe; no hay evidencia de rendimiento en castellano.
- Riesgo de alucinación: no hay datos de evaluación de benchmarks estándar (MMLU, HumanEval, GSM8K), solo métricas de fidelidad frente a BF16, por lo que no se puede acotar el error semántico.
- Rendimiento dependiente de E/S: el Engram de 59,01 GiB se transmite desde NVMe; un almacenamiento lento degradaría la latencia y el throughput.
- Parámetros totales y activos no disponibles, lo que impide verificar tamaños y comparar de forma rigurosa con otras variantes.

## Enlaces

- Hugging Face: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Perfil del autor: https://huggingface.co/florian862-art
- Línea Hy4.1-flash STQ: https://huggingface.co/florian862-art/Hy4.1-flash-STQ-Basalt
- Variante híbrida Q4_K/Q3_K: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q4_K-Q3_K-Basalt
- Variante híbrida Q6_K/NVFP4: https://huggingface.co/florian862-art/Hy4-flash-Hybrid-Q6_K-NVFP4-Basalt
- Versión v1 archivada: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/tree/v1
- Licencia: https://huggingface.co/florian862-art/Hy4-flash-STQ-Basalt/blob/main/LICENSE
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- PR #2593 (soporte Hy4-flash STQ): https://github.com/jesdga95/basalt/pull/2593
- PR #1793 (integración STQ PAIR1 / experts.layout v8): https://github.com/jesdga95/basalt/pull/1793
- PR #1887: https://github.com/jesdga95/basalt/pull/1887
- PR #2215 (multi-GPU `--gpu-mode peer`): https://github.com/jesdga95/basalt/pull/2215
- PR #2422 (kernels AVX2 y enrutado por niveles de VRAM): https://github.com/jesdga95/basalt/pull/2422
- Contribuciones fusionadas del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Donaciones (Ko-fi): https://ko-fi.com/florian862art
