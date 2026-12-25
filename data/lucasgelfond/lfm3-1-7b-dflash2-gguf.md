# lucasgelfond/LFM3-1.7B-DFlash2-GGUF

## Resumen

`lucasgelfond/LFM3-1.7B-DFlash2-GGUF` es una conversión no oficial a GGUF del modelo borrador (drafter) DFlash2 de LiquidAI, pensado para decodificación especulativa sobre el modelo base LFM3-1.7B. No es un modelo generativo autónomo: propone tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar el resultado final. La conversión la firma el usuario `lucasgelfond`, no LiquidAI.

El repositorio empaqueta los pesos en BF16 (338.797.824 parámetros según los metadatos del Hub) con el mismo diseño de tensores que el GGUF oficial de LiquidAI, pero añadiendo un metadato que el motor de Magnitude necesita y que el GGUF oficial no declara: `dflash.attention.causal = false`.

Su relevancia es de nicho: solo es útil si se ejecuta en el motor de decodificación especulativa de Magnitude junto a LFM3-1.7B. Para inferencia habitual conviene usar el modelo objetivo o el drafter oficial. El repo ocupa 0,7 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No especificada en la model card del repo; modelo base LiquidAI/LFM3-1.7B-DFlash2 (drafter para decodificación especulativa) |
| Parametros totales | 338.797.824 (metadatos del Hub sobre pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se convierten en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiquetada como `other`) |
| Formato de pesos | GGUF (BF16), compatibles con el motor de Magnitude |

## Arquitectura y entrenamiento

El repositorio es una conversión de pesos: parte de los safetensors de `LiquidAI/LFM3-1.7B-DFlash2` y los transforma a GGUF manteniendo el layout de tensores del GGUF oficial de LiquidAI. La única modificación funcional documentada es la inclusión del metadato `dflash.attention.causal = false`, requisito del motor de Magnitude que el GGUF oficial no declara. Con 338,8 millones de parámetros y sin componente activo indicado, se trata de un modelo pequeño en comparación con el objetivo LFM3-1.7B, lo que encaja con su papel de drafter.

No se detalla en la información disponible la arquitectura interna (tipo de atención, número de capas o configuración de DFlash2), ni el volumen o composición de los datos de entrenamiento, ni si hubo fases de alineación como RLHF o DPO. Tampoco se describe cómo se entrenó el componente DFlash para proponer tokens en paralelo.

## Capacidades

- Decodificación especulativa: genera tokens candidatos que LFM3-1.7B verifica y acepta o rechaza.
- No genera texto de forma autónoma; sin el modelo objetivo no produce salida útil.
- Compatible con el motor de Magnitude mediante el metadato de atención no causal.
- Compatible con endpoints según las etiquetas del Hub (`endpoints_compatible`).
- Etiquetado como `feature-extraction` en el Hub.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta ningún modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Aceleración de inferencia con el motor de Magnitude: cargar este GGUF como drafter junto a LFM3-1.7B para reducir la latencia por token cuando el motor lo soporta.
- Evaluación de decodificación especulativa: probar la tasa de aceptación del drafter frente al modelo objetivo y medir el ahorro de tiempo.
- Despliegue de bajo nivel de memoria en el drafter: 338,8 millones de parámetros en BF16 lo mantienen ligero frente a LFM3-1.7B, dejando la mayor parte de la VRAM disponible para el modelo objetivo.
- Investigación sobre drafters y control de calidad de GGUF: validar la conversión frente al GGUF oficial y comprobar el efecto del metadato de atención no causal.
- Integración en pipelines locales: usar GGUF con runtimes que soporten el formato como base para pruebas de infraestructura, siempre que el motor implemente la especificación DFlash.
- Pruebas de compatibilidad entre modelos: comprobar si un drafter DFlash2 puede emparejarse con variantes cuantizadas de LFM3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se documentan tasa de aceptación del drafter, factores de aceleración ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: al menos unos 0,7 GB en BF16 para el drafter (aproximadamente 2 bytes por parámetro en 338,8 millones); el modelo objetivo LFM3-1.7B suma su propia huella.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: los requisitos no son públicos; por tamaño, el drafter es ligero y el determinante es el modelo objetivo.
- Despliegue: motor de Magnitude (según el README) y en general runtimes GGUF que implementen DFlash; llama.cpp, vLLM, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucasgelfond/LFM3-1.7B-DFlash2-GGUF` (esta ficha) | 338.797.824 | no disponible | sin datos publicados | LFM Open License v1.0 | GGUF en Hugging Face |
| `LiquidAI/LFM3-1.7B-DFlash2-GGUF` (GGUF oficial) | no disponible en la información | no disponible | sin datos publicados | LFM Open License v1.0 (según el original) | GGUF en Hugging Face |
| `LiquidAI/LFM3-1.7B-DFlash2` (safetensors) | no disponible en la información | no disponible | sin datos publicados | LFM Open License v1.0 | safetensors en Hugging Face |
| `LiquidAI/LFM3-1.7B` (modelo objetivo) | no disponible en la información | no disponible | sin datos publicados | no disponible | Hugging Face |

La diferencia práctica entre el GGUF oficial y esta conversión es el metadato `dflash.attention.causal = false`, requerido por Magnitude y ausente en el oficial.

## Limitaciones y advertencias

- Es un drafter: no genera texto por sí mismo y no puede usarse como modelo independiente.
- Conversión no oficial; no está validada ni respaldada por LiquidAI.
- La utilidad depende por completo de un motor que implemente DFlash2; fuera de Magnitude no hay garantía de compatibilidad.
- Sesgos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa al no producir salida autónoma; no hay datos éticos del modelo base.
- Contexto, idiomas y cuantizaciones no documentados.
- Licencia LFM Open License v1.0 con etiqueta `other`: su texto puede imponer condiciones al uso comercial, que deben revisarse antes de producción.
- Repositorio recién creado (25 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/lucasgelfond/LFM3-1.7B-DFlash2-GGUF
- Modelo base (safetensors): https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- GGUF oficial de referencia: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/LiquidAI/LFM3-1.7B
- Motor de inferencia Magnitude: https://github.com/magnitudedev/magnitude
